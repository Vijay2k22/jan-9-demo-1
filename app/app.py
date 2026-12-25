"""6F demo: a versioned Python web app serving the architecture video."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import shutil
import sys

VERSION = "Version-1"
VIDEO = Path(__file__).with_name("architecture.mp4")

def page():
    return f"""<!doctype html><html><meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <title>6F | AI-Powered CI/CD Demo</title>
    <body style="background:#101018;color:white;font:18px system-ui;text-align:center;margin:6vh 4vw">
    <h1>6F School of IT</h1><h2>AI-Powered CI/CD with AWS Bedrock</h2>
    <p style="color:#55e697">Production Server — {VERSION}</p>
    <video controls playsinline width="900" style="max-width:100%">
      <source src="/architecture.mp4" type="video/mp4">
    </video></body></html>"""

class App(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            return self.reply(page().encode(), "text/html; charset=utf-8")
        if self.path == "/health":
            return self.reply(VERSION.encode(), "text/plain")
        if self.path == "/architecture.mp4" and VIDEO.is_file():
            self.send_response(200)
            self.send_header("Content-Type", "video/mp4")
            self.send_header("Content-Length", str(VIDEO.stat().st_size))
            self.end_headers()
            with VIDEO.open("rb") as file:
                shutil.copyfileobj(file, self.wfile)
            return
        self.send_error(404)

    def reply(self, data, content_type):
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

if __name__ == "__main__":
    if "--check" in sys.argv:
        assert VERSION in ("Version-1", "Version-2"), "Invalid app version"
        assert VERSION in page() and VIDEO.is_file(), "App or video missing"
        print(f"Validation passed: {VERSION}")
    else:
        ThreadingHTTPServer(("0.0.0.0", 8080), App).serve_forever()
