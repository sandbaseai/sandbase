# Fish Audio API: 4 endpoints with pricing and code examples

Call 4 Fish Audio endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fish-audio/get-pricing`](../models/fish-audio/get-pricing.md) | Retrieving Fish Audio Free, Plus, and Pro plan prices, billing options, descriptions, and user ratings. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fish-audio%2Fget-pricing#inspect) |
| [`fish-audio/get-voice`](../models/fish-audio/get-voice.md) | Inspecting details and sample clips of a specific Fish Audio TTS voice model. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=fish-audio%2Fget-voice#inspect) |
| [`fish-audio/search-docs`](../models/fish-audio/search-docs.md) | Finding Fish Audio API reference guides, SDK quickstarts, or streaming documentation URLs. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fish-audio%2Fsearch-docs#inspect) |
| [`fish-audio/search-voices`](../models/fish-audio/search-voices.md) | Finding AI text-to-speech voice models on Fish Audio by keyword, language code, tag, or popularity. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fish-audio%2Fsearch-voices#inspect) |

## Quick start

[Preview `fish-audio/get-pricing` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fish-audio%2Fget-pricing) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fish-audio/get-pricing"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
