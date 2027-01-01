# 采招网 bidcenter.com.cn API: 4 endpoints with pricing and code examples

Call 4 采招网 bidcenter.com.cn endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bidcenter-com-cn/get-notice`](../models/bidcenter-com-cn/get-notice.md) | After search_notices or list_notices, to read one notice. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bidcenter-com-cn%2Fget-notice#inspect) |
| [`bidcenter-com-cn/list-notices`](../models/bidcenter-com-cn/list-notices.md) | Use to enumerate recent notices of one category (optionally one province) without a keyword, or to go beyond the 800-result search cap. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bidcenter-com-cn%2Flist-notices#inspect) |
| [`bidcenter-com-cn/search-notices`](../models/bidcenter-com-cn/search-notices.md) | Start here to find notices by keyword; take `news_id` and `news_type` (or `url`) from a row into get_notice. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bidcenter-com-cn%2Fsearch-notices#inspect) |
| [`bidcenter-com-cn/suggest-keywords`](../models/bidcenter-com-cn/suggest-keywords.md) | To expand or correct a search term before search_notices. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bidcenter-com-cn%2Fsuggest-keywords#inspect) |

## Quick start

[Preview `bidcenter-com-cn/get-notice` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bidcenter-com-cn%2Fget-notice) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bidcenter-com-cn/get-notice", "news_id": "462469747", "news_type": "1"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
