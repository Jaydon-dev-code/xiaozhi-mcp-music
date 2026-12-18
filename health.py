"""极简 HTTP 健康端点：防 Render 15 分钟休眠。"""
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

def start_health():
    port = int(os.environ.get("PORT", "10000"))
    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(b"music-mcp alive")
        def log_message(self, *a):
            pass
    server = HTTPServer(("0.0.0.0", port), H)
    print(f"health server on :{port}", flush=True)
    server.serve_forever()

if __name__ == "__main__":
    start_health()
