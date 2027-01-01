# Stack Overflow API: 5 endpoints with pricing and code examples

Call 5 Stack Overflow endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`stackoverflow/answers`](../models/stackoverflow/answers.md) | List answers for a specific Stack Overflow or Stack Exchange question by providing its link or numeric ID. Each entry includes the… | $0.019188 per run in this example (actual price may vary) |
| [`stackoverflow/post-detail`](../models/stackoverflow/post-detail.md) | Get full question details from Stack Overflow or Stack Exchange sites using a question URL or ID. Returns the plain-text question body,… | $0.001 per run in this example (actual price may vary) |
| [`stackoverflow/profile`](../models/stackoverflow/profile.md) | Get public profile details for a Stack Overflow or Stack Exchange user using their account ID or profile link. | $0.009 per run in this example (actual price may vary) |
| [`stackoverflow/search`](../models/stackoverflow/search.md) | Search questions across Stack Overflow or other Stack Exchange communities using keywords and optional tag filters. Returns question… | $0.006 per run in this example (actual price may vary) |
| [`stackoverflow/trending`](../models/stackoverflow/trending.md) | List hot, top-voted, or recently active questions from Stack Overflow and other Stack Exchange sites, with optional tag filtering. | $0.006 per run in this example (actual price may vary) |

## Quick start

[Preview `stackoverflow/answers` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=stackoverflow%2Fanswers) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stackoverflow/answers", "url": "https://stackoverflow.com/questions/11227809"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
