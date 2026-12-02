# server-status 匿名读取探针

用来复现并确认 `SERVER_STATUS_WEB_ACCESS_KEY` 为空时，dashboard 与读接口的匿名可访问边界。

不是攻击工具，只发三个 GET，不写任何数据。

## 背景

`server-status` 的 CHANGELOG v0.30.3：

> Allow anonymous dashboard and read API access when `SERVER_STATUS_WEB_ACCESS_KEY` is empty.
> A configured key requires HTTP Basic authentication with the `viewer` username.

我们照 `docs/deployment.md` 的默认 compose 起了一套，发现读接口确实没有拦截。
想确认这是刻意设计，还是「修 401 时顺带把空值也放开」的副作用。

## 用法

```bash
python probe.py --base http://127.0.0.1:8080
```

默认探测：

```
/api/v1/nodes
/api/v1/nodes/current
/api/v1/health
```

只想看单个路径：

```bash
python probe.py --base http://127.0.0.1:8080 --path /api/v1/nodes
```

## 输出示例

```
base = http://127.0.0.1:8080
/api/v1/nodes                200 {"nodes":[...]}
/api/v1/nodes/current        200 {"nodes":[...]}
/api/v1/health               200 {"status":"ok"}
```

如果读接口返回 401，说明该实例配了 `SERVER_STATUS_WEB_ACCESS_KEY`，
那问题 2（读/写两套 key）就不成立了。

## 结构

| 文件 | 作用 |
|---|---|
| `probe.py` | 入口，三个 GET |
| `common.py` | 公共请求封装（UA / 重试 / gzip），与其它探针脚本共用 |

## 不做的事

- 不发 POST，不碰 `/api/v1/reports`
- 不写库、不改配置
- 不扫描网段，只打命令行给的 base
