# Waveinflu API: 3 endpoints with pricing and code examples

Call 3 Waveinflu endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`waveinflu/creator-search`](../models/waveinflu/creator-search.md) | Finds creators from a natural-language brief instead of a seed account. `platform` and `query` are required; add `limit` (1–100, default… | [$0.004977–$0.4977 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=waveinflu%2Fcreator-search#inspect) |
| [`waveinflu/email-lookup`](../models/waveinflu/email-lookup.md) | Looks up the contact email for one Instagram, TikTok, or YouTube creator from a profile URL. | [$0.001991 per call](https://sandbaseai.github.io/cli/?model=waveinflu%2Femail-lookup#inspect) |
| [`waveinflu/similar-creators`](../models/waveinflu/similar-creators.md) | Finds creators similar to a seed account on Instagram, TikTok, or YouTube. | [$0.004977–$0.4977 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=waveinflu%2Fsimilar-creators#inspect) |

## Quick start

[Preview `waveinflu/creator-search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=waveinflu%2Fcreator-search) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "waveinflu/creator-search", "query": "beauty creators in the US"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
