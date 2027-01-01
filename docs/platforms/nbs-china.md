# NBS China API: 3 endpoints with pricing and code examples

Call 3 NBS China endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`stats-gov-cn/get-release`](../models/stats-gov-cn/get-release.md) | Reading the full statistical commentary and data narrative of a release returned by list_releases_cn or list_releases_en. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=stats-gov-cn%2Fget-release#inspect) |
| [`stats-gov-cn/list-releases-cn`](../models/stats-gov-cn/list-releases-cn.md) | Monitoring China macro indicators including CPI, PPI, industrial production, retail sales, and fixed-asset investment in Chinese. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=stats-gov-cn%2Flist-releases-cn#inspect) |
| [`stats-gov-cn/list-releases-en`](../models/stats-gov-cn/list-releases-en.md) | Tracking China official macroeconomic press releases in English. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=stats-gov-cn%2Flist-releases-en#inspect) |

## Quick start

[Preview `stats-gov-cn/get-release` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=stats-gov-cn%2Fget-release) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stats-gov-cn/get-release", "url": "https://www.stats.gov.cn/sj/zxfb/202612/t20261215_1966084.html"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
