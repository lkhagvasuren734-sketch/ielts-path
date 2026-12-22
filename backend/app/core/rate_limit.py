"""Small in-process sliding-window rate limiter.

Good enough for a single API instance. For multiple instances, swap the store for Redis
(see docs/ARCHITECTURE.md) — the dependency interface stays the same.
"""
import threading
import time
from collections import defaultdict, deque

from fastapi import Request

from app.core.errors import AppError


PRUNE_EVERY = 300  # seconds
LONGEST_WINDOW = 86400  # the longest window any caller uses (the daily speech limit)
MAX_KEYS = 50_000


class SlidingWindowLimiter:
    def __init__(self) -> None:
        self._hits: dict[str, deque[float]] = defaultdict(deque)
        self._lock = threading.Lock()
        self._pruned_at = time.monotonic()

    def _prune(self, now: float) -> None:
        """Forget keys with no hit inside the longest window, so made-up addresses can't fill the memory."""
        if now - self._pruned_at < PRUNE_EVERY and len(self._hits) < MAX_KEYS:
            return
        self._pruned_at = now
        for key in [k for k, q in self._hits.items() if not q or q[-1] <= now - LONGEST_WINDOW]:
            del self._hits[key]
        if len(self._hits) >= MAX_KEYS:  # still full of recent keys: drop the tenth first seen longest ago
            for key in list(self._hits)[:MAX_KEYS // 10]:
                del self._hits[key]

    def hit(self, key: str, limit: int, window_seconds: int) -> bool:
        """Count one request. False when the limit is already reached (the refused request is not counted)."""
        now = time.monotonic()
        with self._lock:
            self._prune(now)
            q = self._hits[key]
            while q and q[0] <= now - window_seconds:
                q.popleft()
            if len(q) >= limit:
                return False
            q.append(now)
            return True

    def reached(self, key: str, limit: int, window_seconds: int) -> bool:
        """Whether the limit is reached, without counting anything."""
        now = time.monotonic()
        with self._lock:
            return sum(1 for t in self._hits.get(key, ()) if t > now - window_seconds) >= limit

    def reset(self) -> None:
        with self._lock:
            self._hits.clear()


limiter = SlidingWindowLimiter()


def client_ip(request: Request) -> str:
    # Trust X-Forwarded-For only behind a known proxy; uvicorn --proxy-headers handles that.
    return request.client.host if request.client else "unknown"


def rate_limited() -> AppError:
    return AppError("rate_limited", "Too many requests. Please wait a moment.", 429,
                    "Хэт олон хүсэлт илгээлээ. Түр хүлээгээд дахин оролдоно уу.")


def rate_limit(scope: str, limit: int, window_seconds: int = 60):
    def dependency(request: Request) -> None:
        if not limiter.hit(f"{scope}:{client_ip(request)}", limit, window_seconds):
            raise rate_limited()
    return dependency
