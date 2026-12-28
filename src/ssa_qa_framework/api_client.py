from time import perf_counter
from typing import Any

from playwright.sync_api import APIRequestContext, APIResponse


class APIClient:
    def __init__(self, request: APIRequestContext) -> None:
        self.request = request

    def get(self, path: str, **kwargs: Any) -> APIResponse:
        return self.request.get(path, **kwargs)

    def post(self, path: str, **kwargs: Any) -> APIResponse:
        return self.request.post(path, **kwargs)

    def put(self, path: str, **kwargs: Any) -> APIResponse:
        return self.request.put(path, **kwargs)

    def patch(self, path: str, **kwargs: Any) -> APIResponse:
        return self.request.patch(path, **kwargs)

    def delete(self, path: str, **kwargs: Any) -> APIResponse:
        return self.request.delete(path, **kwargs)

    def measured_get(self, path: str, **kwargs: Any) -> tuple[APIResponse, float]:
        started = perf_counter()
        response = self.get(path, **kwargs)
        elapsed_ms = (perf_counter() - started) * 1000
        return response, elapsed_ms
