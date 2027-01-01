# Sarvam AI API: 4 endpoints with pricing and code examples

Call 4 Sarvam AI endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sarvam/get-doc`](../models/sarvam/get-doc.md) | Reading a specific Sarvam AI guide, model spec, or API reference page by slug or URL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=sarvam%2Fget-doc#inspect) |
| [`sarvam/get-pricing`](../models/sarvam/get-pricing.md) | Checking current Sarvam AI plans (salary as you go, Pro, Growth, Business, Enterprise) and per-model INR token pricing. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=sarvam%2Fget-pricing#inspect) |
| [`sarvam/list-models`](../models/sarvam/list-models.md) | Discovering models hosted on Sarvam AI Token Factory, comparing context windows, modalities, and INR token pricing. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=sarvam%2Flist-models#inspect) |
| [`sarvam/search-docs`](../models/sarvam/search-docs.md) | Finding Sarvam AI speech-to-text, text-to-speech, translation, Document AI, Voice Agents, or Token Factory doc pages. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=sarvam%2Fsearch-docs#inspect) |

## Quick start

[Preview `sarvam/get-doc` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sarvam%2Fget-doc) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sarvam/get-doc", "path": "api/getting-started/quickstart"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
