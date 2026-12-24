# Render 部署指南（xiaozhi-music-mcp bridge）

> 目标：把「WS 连小智云端 + 音乐 MCP」部署到 Render 云端常驻，设备点歌不依赖本机开机。

## 前置确认
- bridge.py 已含 health HTTP 线程（Render health check 用）
- MCP_ENDPOINT 从 xiaozhi.me 控制台智能体页面复制（wss://...token=...）

## 方式 A：GitHub 连仓自动部署（推荐）
1. 把本仓库改动推到 GitHub（ABUGG-007/xiaozhi-mcp-music）
2. Render 后台 → New → Web Service → 连接 GitHub 仓库
3. 配置：
   - Runtime: Python
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python bridge.py`
   - 环境变量（Environment 标签）：
     - `MCP_ENDPOINT` = 你的 wss://...token 串
     - `MUSIC_SOURCES` = kuwo,netease
     - `PORT` = 10000（Render 自动注入，健康检查用）
4. Create Web Service → 等 build 完 → 状态 Live

## 方式 B：直接在 Render 后台用 Blueprint
- render.yaml 已在仓库根目录，连仓后选 Blueprint 自动读配置

## 验收
1. Logs 标签看到：health server listening on :10000 + Successfully connected
2. 浏览器访问 https://<服务名>.onrender.com/ 返回 music-mcp alive
3. 真机喊「你好小智」→「播放小猪佩奇的主题歌」→ 有声 = 全链路通

## 注意
- 免费层 15 分钟无 HTTP 入站流量会休眠；UptimeRobot 每 5 分钟 ping `https://<服务名>.onrender.com/` 保活
- MCP_ENDPOINT 泄漏=任何人可控你的智能体工具，**不要提交到公开仓库**