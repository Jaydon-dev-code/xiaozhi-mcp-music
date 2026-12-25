# Render 免费层部署：xiaozhi-mcp-music（音乐解析 MCP）
# V2：加入 mcp_config.json（bridge.py 需要，V1 缺失导致 No enabled mcpServers）
FROM python:3.13-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends curl && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
COPY health.py .
COPY mcp_config.json .

ENV PYTHONUNBUFFERED=1
ENV PORT=10000

COPY start.sh .
RUN chmod +x start.sh
CMD ["python", "bridge.py"]
