from __future__ import annotations

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, ClassVar
from urllib.parse import urlparse


class MockApiServer:
    def __init__(self, host: str = "127.0.0.1", port: int = 0) -> None:
        self.host = host
        self.port = port
        self._server: ThreadingHTTPServer | None = None
        self._thread: threading.Thread | None = None

    def __enter__(self) -> MockApiServer:
        _Handler.reset()
        self._server = ThreadingHTTPServer((self.host, self.port), _Handler)
        self.port = self._server.server_address[1]
        self._thread = threading.Thread(target=self._server.serve_forever, daemon=True)
        self._thread.start()
        return self

    def __exit__(self, *args: object) -> None:
        if self._server is not None:
            self._server.shutdown()
            self._server.server_close()
        if self._thread is not None:
            self._thread.join(timeout=2)

    @property
    def base_url(self) -> str:
        return f"http://{self.host}:{self.port}"


class _Handler(BaseHTTPRequestHandler):
    items: ClassVar[dict[int, dict[str, Any]]] = {
        1: {"id": 1, "name": "first", "quantity": 1},
        2: {"id": 2, "name": "second", "quantity": 2},
    }

    @classmethod
    def reset(cls) -> None:
        cls.items = {
            1: {"id": 1, "name": "first", "quantity": 1},
            2: {"id": 2, "name": "second", "quantity": 2},
        }

    def log_message(self, format: str, *args: object) -> None:
        return

    def _send_json(self, status: int, payload: Any) -> None:
        body = json.dumps(payload).encode()
        self.send_response(status)
        if status == 204:
            self.end_headers()
            return
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read_json(self) -> dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0"))
        if length == 0:
            return {}
        payload = json.loads(self.rfile.read(length))
        if not isinstance(payload, dict):
            raise ValueError("JSON body must be an object")
        return payload

    def _item_id(self) -> int | None:
        path = urlparse(self.path).path
        prefix = "/items/"
        if not path.startswith(prefix):
            return None
        try:
            return int(path.removeprefix(prefix))
        except ValueError:
            return None

    def _validate_item(self, payload: dict[str, Any]) -> tuple[bool, str]:
        name = payload.get("name")
        quantity = payload.get("quantity")
        if not isinstance(name, str) or not 1 <= len(name) <= 100:
            return False, "name must contain 1-100 characters"
        if (
            not isinstance(quantity, int)
            or isinstance(quantity, bool)
            or not 0 <= quantity <= 1000
        ):
            return False, "quantity must be an integer from 0 to 1000"
        return True, ""

    def do_GET(self) -> None:
        path = urlparse(self.path).path
        if path == "/health":
            self._send_json(200, {"status": "ok"})
            return
        if path == "/items":
            self._send_json(200, list(self.items.values()))
            return
        item_id = self._item_id()
        if item_id is not None and item_id in self.items:
            self._send_json(200, self.items[item_id])
            return
        self._send_json(404, {"detail": "not found"})

    def do_POST(self) -> None:
        if urlparse(self.path).path != "/items":
            self._send_json(404, {"detail": "not found"})
            return
        try:
            payload = self._read_json()
        except (json.JSONDecodeError, UnicodeDecodeError, ValueError):
            self._send_json(400, {"detail": "invalid JSON"})
            return
        valid, detail = self._validate_item(payload)
        if not valid:
            self._send_json(422, {"detail": detail})
            return
        item_id = max(self.items, default=0) + 1
        item = {"id": item_id, **payload}
        self.items[item_id] = item
        self._send_json(201, item)

    def do_PUT(self) -> None:
        item_id = self._item_id()
        if item_id is None or item_id not in self.items:
            self._send_json(404, {"detail": "not found"})
            return
        try:
            payload = self._read_json()
        except (json.JSONDecodeError, UnicodeDecodeError, ValueError):
            self._send_json(400, {"detail": "invalid JSON"})
            return
        valid, detail = self._validate_item(payload)
        if not valid:
            self._send_json(422, {"detail": detail})
            return
        item = {"id": item_id, **payload}
        self.items[item_id] = item
        self._send_json(200, item)

    def do_PATCH(self) -> None:
        item_id = self._item_id()
        if item_id is None or item_id not in self.items:
            self._send_json(404, {"detail": "not found"})
            return
        try:
            payload = self._read_json()
        except (json.JSONDecodeError, UnicodeDecodeError, ValueError):
            self._send_json(400, {"detail": "invalid JSON"})
            return
        current = self.items[item_id]
        candidate = {**current, **payload}
        valid, detail = self._validate_item(candidate)
        if not valid:
            self._send_json(422, {"detail": detail})
            return
        self.items[item_id] = candidate
        self._send_json(200, candidate)

    def do_DELETE(self) -> None:
        item_id = self._item_id()
        if item_id is None or item_id not in self.items:
            self._send_json(404, {"detail": "not found"})
            return
        del self.items[item_id]
        self._send_json(204, {})
