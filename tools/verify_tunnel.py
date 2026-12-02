"""一次性排查脚本：验证临时公网隧道（cloudflared）的鉴权与接口是否正常。

用法（令牌不再硬编码）：
    $env:MCAI_TUNNEL_URL = "https://<本次隧道域名>.trycloudflare.com"
    $env:MCAI_TOKEN = "<当前隧道令牌>"
    python tools/verify_tunnel.py

历史：2026-12-02 之前，本文件把临时隧道地址与令牌直接写在代码里并已入库
（GitHub issue #1 同类问题）。临时隧道的令牌用完即弃，但写进公开仓库仍是错的，
现在改为只从环境变量读，缺任一项就明确报错退出。
"""
import json
import os
import urllib.error
import urllib.request

base = os.environ.get("MCAI_TUNNEL_URL", "").strip().rstrip("/")
token = os.environ.get("MCAI_TOKEN", "").strip()
if not base or not token:
    raise SystemExit("请先设置 MCAI_TUNNEL_URL 与 MCAI_TOKEN 两个环境变量")

def get(path, auth=False):
    req = urllib.request.Request(base + path)
    if auth:
        req.add_header("Authorization", "Bearer " + token)
    try:
        r = urllib.request.urlopen(req, timeout=20)
        return r.status, r.read()[:200].decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read()[:200].decode("utf-8", "replace")

print("health        :", get("/api/v1/health"))
print("answer 无令牌 :", get("/api/v1/answer?q=%E4%BB%80%E4%B9%88%E6%98%AF%E5%85%83%E6%84%8F%E8%AF%86"))
print("answer 带令牌 :", get("/api/v1/answer?q=%E4%BB%80%E4%B9%88%E6%98%AF%E5%85%83%E6%84%8F%E8%AF%86", True))
