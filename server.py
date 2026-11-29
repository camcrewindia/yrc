import http.server
import os
import socketserver

PORT = 3000
DIRECTORY = os.path.dirname(os.path.abspath(__file__))


class StaticSiteHandler(http.server.SimpleHTTPRequestHandler):
    """Serve mirrored .php pages as HTML and default / to index.php."""

    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        ".php": "text/html; charset=utf-8",
        ".webp": "image/webp",
        ".svg": "image/svg+xml",
        ".woff2": "font/woff2",
        ".woff": "font/woff",
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
        self.send_header("Pragma", "no-cache")
        super().end_headers()

    def do_GET(self):
        if self.path == "/" or self.path.startswith("/?"):
            self.path = "/index.html"
        elif ".php" in self.path:
            self.path = self.path.replace(".php", ".html")
        return super().do_GET()


if __name__ == "__main__":
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("127.0.0.1", PORT), StaticSiteHandler) as httpd:
        print(f"Serving {DIRECTORY} at http://localhost:{PORT}", flush=True)
        httpd.serve_forever()
