# Zippopotam.us Postal Code Lookup API: 2 endpoints with pricing and code examples

Call 2 Zippopotam.us Postal Code Lookup endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`zippopotam-us/lookup-place`](../models/zippopotam-us/lookup-place.md) | Use when you have a country, state abbreviation, and city name and want all associated postal codes. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=zippopotam-us%2Flookup-place#inspect) |
| [`zippopotam-us/lookup-postal-code`](../models/zippopotam-us/lookup-postal-code.md) | Use when you have a 2-letter ISO country code and a postal/ZIP code and need the matching city, state, and coordinates. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=zippopotam-us%2Flookup-postal-code#inspect) |

## Quick start

[Preview `zippopotam-us/lookup-place` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=zippopotam-us%2Flookup-place) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zippopotam-us/lookup-place", "country": "US", "place": "Beverly Hills", "state": "CA"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
