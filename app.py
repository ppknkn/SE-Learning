"""HomeOps learning service. Run with: python app.py"""
import os
import platform
import json
import socket
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

VERSION = os.getenv("APP_VERSION", "dev")


def status():
    return {
        "time": datetime.now(timezone.utc).isoformat(timespec="milliseconds"),
        "server": socket.gethostname(),
        "version": VERSION,
        "os": platform.system(),
        "python_version": platform.python_version(),
    }


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/":
            self.send_error(404)
            return
        body = json.dumps(status(), indent=2).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    address = (os.getenv("BIND_HOST", "127.0.0.1"), 8831)
    with ThreadingHTTPServer(address, Handler) as httpd:
        print(f"Listening on {address[0]}:{address[1]}", flush=True)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass
