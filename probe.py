#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""server-status 匿名读取探针

只发 GET，不写数据。用于确认 SERVER_STATUS_WEB_ACCESS_KEY 为空时读接口是否匿名。
"""
import argparse
import json
import sys

import common  # noqa: F401  公共请求封装

DEFAULT_PATHS = ("/api/v1/nodes", "/api/v1/nodes/current", "/api/v1/health")


def probe(base, paths):
    print("base = %s" % base)
    for path in paths:
        url = base.rstrip("/") + path
        try:
            data = common.get(url, timeout=6)
        except Exception as e:
            print("%-28s ERR %s: %s" % (path, type(e).__name__, str(e)[:60]))
            continue
        body = data if isinstance(data, (bytes, str)) else str(data)
        if isinstance(body, bytes):
            body = body.decode("utf-8", "replace")
        print("%-28s %s" % (path, (body or "").strip().replace("\n", " ")[:160]))


def main():
    ap = argparse.ArgumentParser(description="匿名读取探针（只读）")
    ap.add_argument("--base", default="http://127.0.0.1:8080", help="中心服务地址")
    ap.add_argument("--path", action="append", default=None, help="只探指定路径，可重复")
    a = ap.parse_args()
    paths = tuple(a.path) if a.path else DEFAULT_PATHS
    probe(a.base, paths)


if __name__ == "__main__":
    main()
