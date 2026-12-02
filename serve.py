#!/usr/bin/env python3
"""Serve the presentation at http://127.0.0.1:8765/culture"""

from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = "/Users/marjona/projectforeng"
PORT = 8765


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path in ("/", "/culture/"):
            self.send_response(302)
            self.send_header("Location", "/culture")
            self.end_headers()
            return
        if path == "/culture":
            self.path = "/culture-and-netiquette.html"
        return super().do_GET()


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
