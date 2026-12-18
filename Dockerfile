# Render 免费层部署：xiaozhi-mcp-music（音乐解析 MCP）
# 结构：bridge.py（出站 WebSocket 连 xiaozhi.me）+ 极简 HTTP health 端口（防 Render 休眠探测用）
FROM python:3.13-slim

WORKDIR /app

# 系统依赖最小化
RUN apt-get update && apt-get install -y --no-install-recommends curl && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# health.py：极简 HTTP 服务，绑定 $PORT（Render 注入）
COPY health.py .

ENV PYTHONUNBUFFERED=1

# 启动脚本：同时拉起 bridge.py 与 health server
COPY start.sh .
RUN chmod +x start.sh
CMD ["./start.sh"]
