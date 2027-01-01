# XP API: 3 endpoints with pricing and code examples

Call 3 XP endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`xp/events-search`](../models/xp/events-search.md) | Find upcoming events in XP's catalog (concerts, sports, theater, comedy) by words in the title, performer or venue id, city, state,… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=xp%2Fevents-search#inspect) |
| [`xp/performers-search`](../models/xp/performers-search.md) | Find an artist, team or comedian on XP by name (fuzzy, popular ones first) or league. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=xp%2Fperformers-search#inspect) |
| [`xp/venues-search`](../models/xp/venues-search.md) | Find a venue on XP by name (fuzzy, popular ones first), city, state or country. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=xp%2Fvenues-search#inspect) |

## Quick start

[Preview `xp/events-search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=xp%2Fevents-search) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xp/events-search"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
