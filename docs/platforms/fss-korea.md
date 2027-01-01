# FSS Korea API: 3 endpoints with pricing and code examples

Call 3 FSS Korea endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fss-or-kr/get-post`](../models/fss-or-kr/get-post.md) | Extracting the full text and PDF/HWP attachments of a specific FSS press release or notice returned by list_press_releases or… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fss-or-kr%2Fget-post#inspect) |
| [`fss-or-kr/list-english-press-releases`](../models/fss-or-kr/list-english-press-releases.md) | Reading official English-language announcements and market statistics published by Korea's Financial Supervisory Service. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fss-or-kr%2Flist-english-press-releases#inspect) |
| [`fss-or-kr/list-press-releases`](../models/fss-or-kr/list-press-releases.md) | Monitoring Korean FSS regulatory announcements, supervisory actions, financial market statistics, and policy press releases. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fss-or-kr%2Flist-press-releases#inspect) |

## Quick start

[Preview `fss-or-kr/get-post` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fss-or-kr%2Fget-post) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fss-or-kr/get-post", "url": "https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250680&menuNo=200218&pageIndex=1"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
