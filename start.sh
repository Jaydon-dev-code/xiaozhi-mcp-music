#!/bin/bash
# health 端口先起（Render 探测）
python health.py &
# bridge.py 前台运行（MCP 出站连接 xiaozhi.me，断线自动重连）
exec python bridge.py
