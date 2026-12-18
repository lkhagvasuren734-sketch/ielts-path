"""Route class that strips every Mongolian field from the JSON an English-only student (B2+, or any IELTS endpoint) is about to receive."""
import json
from typing import Callable

from fastapi import Request, Response
from fastapi.routing import APIRoute

from app.services import mn_policy


class EnglishOnlyRoute(APIRoute):
    def get_route_handler(self) -> Callable:
        original = super().get_route_handler()

        async def handler(request: Request) -> Response:
            response = await original(request)
            english_only = getattr(request.state, "english_only", False) or mn_policy.path_english_only(request.url.path)
            if english_only and response.status_code < 300 and "application/json" in response.headers.get("content-type", ""):
                body = mn_policy.scrub(json.loads(response.body))
                payload = json.dumps(body, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
                response.body = payload
                response.headers["content-length"] = str(len(payload))
            return response

        return handler
