"""极简 HTTP 健康端点：防 Render 15 分钟休眠。
V3：支持 GET/HEAD/POST 全方法 + 任意路径（UptimeRobot 各种探测模式均兼容）。"""
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = int(os.environ.get("PORT", "10000"))

class H(BaseHTTPRequestHandler):
    def _ok(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", "15")
        self.end_headers()

    def do_GET(self):
        self._ok()
        self.wfile.write(b"music-mcp alive")

    def do_HEAD(self):
        self._ok()

    def do_POST(self):
        # 读掉请求体再响应，避免连接残留
        length = int(self.headers.get("Content-Length", 0) or 0)
        if length:
            self.rfile.read(length)
        self._ok()
        self.wfile.write(b"music-mcp alive")

    def log_message(self, *a):
        pass

def start_health():
    server = HTTPServer(("0.0.0.0", PORT), H)
    print(f"health server on :{PORT}", flush=True)
    server.serve_forever()

if __name__ == "__main__":
    start_health()
