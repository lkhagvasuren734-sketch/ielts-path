"""Small in-process sliding-window rate limiter.

Good enough for a single API instance. For multiple instances, swap the store for Redis
(see docs/ARCHITECTURE.md) — the dependency interface stays the same.
"""
import threading
import time
from collections import defaultdict, deque

from fastapi import Request

from app.core.errors import AppError


class SlidingWindowLimiter:
    def __init__(self) -> None:
        self._hits: dict[str, deque[float]] = defaultdict(deque)
        self._lock = threading.Lock()

    def hit(self, key: str, limit: int, window_seconds: int) -> bool:
        now = time.monotonic()
        with self._lock:
            q = self._hits[key]
            while q and q[0] <= now - window_seconds:
                q.popleft()
            if len(q) >= limit:
                return False
            q.append(now)
            return True

    def reset(self) -> None:
        with self._lock:
            self._hits.clear()


limiter = SlidingWindowLimiter()


def client_ip(request: Request) -> str:
    # Trust X-Forwarded-For only behind a known proxy; uvicorn --proxy-headers handles that.
    return request.client.host if request.client else "unknown"


def rate_limit(scope: str, limit: int, window_seconds: int = 60):
    def dependency(request: Request) -> None:
        if not limiter.hit(f"{scope}:{client_ip(request)}", limit, window_seconds):
            raise AppError("rate_limited", "Too many requests. Please wait a moment.", 429,
                           "Хэт олон хүсэлт илгээлээ. Түр хүлээгээд дахин оролдоно уу.")
    return dependency
