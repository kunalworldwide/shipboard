"""Shipboard demo server.

Run: python3 app.py [--port 8000]
Open: http://127.0.0.1:8000
"""
import argparse
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from shipboard.dashboard import filter_items, load_items, render_page, summarize

DATA_PATH = Path("data/items.json")
STATIC_PATH = Path("web/style.css")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/static/style.css":
            self._send(200, STATIC_PATH.read_bytes(), "text/css")
            return
        if parsed.path != "/":
            self._send(404, b"not found", "text/plain")
            return
        query = parse_qs(parsed.query)
        status = (query.get("status") or ["all"])[0]
        data = load_items(DATA_PATH)
        visible = filter_items(data["items"], status)
        summary = summarize(data["items"])
        page = render_page(data, visible, summary, status)
        self._send(200, page.encode("utf-8"), "text/html; charset=utf-8")

    def _send(self, code, body, content_type):
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):  # noqa: A002 - stdlib signature
        pass  # keep the demo terminal clean on camera


def main():
    parser = argparse.ArgumentParser(description="Shipboard demo server")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    server = HTTPServer(("127.0.0.1", args.port), Handler)
    print("Shipboard running at http://127.0.0.1:" + str(args.port) + " (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
