"""极简 HTTP 健康端点：防 Render 15 分钟休眠。
UptimeRobot/浏览器 GET / 或 /health 都返回 200。"""
import os
import threading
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
    server.serve_forever()

def start():
    threading.Thread(target=start_health, daemon=True).start()
