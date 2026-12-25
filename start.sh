#!/bin/bash
# bridge.py 前台运行（MCP 出站连接 xiaozhi.me，断线自动重连；内置 health HTTP 服务绑定 $PORT）
exec python bridge.py