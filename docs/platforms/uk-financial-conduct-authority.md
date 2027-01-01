# UK Financial Conduct Authority API: 2 endpoints with pricing and code examples

Call 2 UK Financial Conduct Authority endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fca-org-uk/get-page`](../models/fca-org-uk/get-page.md) | Extracting the full text, dates, categories, and PDF attachment links from an fca.org.uk news, publication, or warning page. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fca-org-uk%2Fget-page#inspect) |
| [`fca-org-uk/list-feed`](../models/fca-org-uk/list-feed.md) | Listing or filtering recent FCA press releases, speeches, statements, policy statements, consultation papers, or unauthorised-firm warnings. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fca-org-uk%2Flist-feed#inspect) |

## Quick start

[Preview `fca-org-uk/get-page` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fca-org-uk%2Fget-page) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fca-org-uk/get-page", "url": "https://www.fca.org.uk/news/press-releases/fca-opens-investigation-own-gold-global-limited"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
