# METR API: 4 endpoints with pricing and code examples

Call 4 METR endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`metr/get-article`](../models/metr/get-article.md) | Reading full structured text and citations from a specific metr.org evaluation report, blog post, or note URL. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=metr%2Fget-article#inspect) |
| [`metr/list-evaluations`](../models/metr/list-evaluations.md) | Discovering all published METR frontier model evaluation reports (such as GPT-5, Claude, o3, DeepSeek) or browsing site sections. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=metr%2Flist-evaluations#inspect) |
| [`metr/list-feed`](../models/metr/list-feed.md) | Monitoring latest METR AI capability evaluations, time-horizon benchmarks, and threat research updates. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=metr%2Flist-feed#inspect) |
| [`metr/list-notes`](../models/metr/list-notes.md) | Browsing METR's shorter technical notes, methodology writeups, and empirical observations. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=metr%2Flist-notes#inspect) |

## Quick start

[Preview `metr/get-article` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=metr%2Fget-article) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "metr/get-article", "url": "https://metr.org/evaluations/gpt-5-report/"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
