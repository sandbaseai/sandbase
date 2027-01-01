# Ministry of Food and Drug Safety API: 3 endpoints with pricing and code examples

Call 3 Ministry of Food and Drug Safety endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`mfds-go-kr/get-post`](../models/mfds-go-kr/get-post.md) | Reading the full content and downloadable documents of a specific MFDS post. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=mfds-go-kr%2Fget-post#inspect) |
| [`mfds-go-kr/list-board`](../models/mfds-go-kr/list-board.md) | Browsing or searching South Korean food and drug safety standards, recalls, notices, or press releases. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=mfds-go-kr%2Flist-board#inspect) |
| [`mfds-go-kr/list-sitemap`](../models/mfds-go-kr/list-sitemap.md) | Discovering indexed URLs, last-modified dates, and priorities published in MFDS's XML sitemap. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=mfds-go-kr%2Flist-sitemap#inspect) |

## Quick start

[Preview `mfds-go-kr/get-post` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=mfds-go-kr%2Fget-post) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mfds-go-kr/get-post", "url": "https://www.mfds.go.kr/brd/m_211/view.do?seq=15002"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
