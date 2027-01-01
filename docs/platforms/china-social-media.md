# China Social Media API: 1 endpoints with pricing and code examples

Call 1 China Social Media endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`cn-social/search`](../models/cn-social/search.md) | Search recent posts and articles across Chinese news sites, Weibo, WeChat, Zhihu, Douyin, Xiaohongshu, Bilibili and Kuaishou by keyword,… | [$0.028571 per call](https://sandbaseai.github.io/cli/?model=cn-social%2Fsearch#inspect) |

## Quick start

[Preview `cn-social/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=cn-social%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cn-social/search", "keyword": "人工智能", "source": "ALL", "start": "2026-10-19 00:00:00", "end": "2026-11-02 00:00:00"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
