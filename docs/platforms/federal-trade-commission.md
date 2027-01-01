# Federal Trade Commission API: 3 endpoints with pricing and code examples

Call 3 Federal Trade Commission endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ftc/list-blog-posts`](../models/ftc/list-blog-posts.md) | Reading official FTC business guidance, competition analysis, and consumer fraud data spotlights. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ftc%2Flist-blog-posts#inspect) |
| [`ftc/list-early-termination-notices`](../models/ftc/list-early-termination-notices.md) | Monitoring HSR antitrust merger clearance early termination notices published by the FTC. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ftc%2Flist-early-termination-notices#inspect) |
| [`ftc/list-press-releases`](../models/ftc/list-press-releases.md) | Tracking Federal Trade Commission enforcement actions, antitrust cases, consumer protection settlements, and press releases. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ftc%2Flist-press-releases#inspect) |

## Quick start

[Preview `ftc/list-blog-posts` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ftc%2Flist-blog-posts) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ftc/list-blog-posts"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
