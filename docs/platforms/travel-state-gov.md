# Travel.State.Gov API: 3 endpoints with pricing and code examples

Call 3 Travel.State.Gov endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`travel-state/advisories`](../models/travel-state/advisories.md) | Which destinations are Level 4 Do Not Travel, or what the U.S. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=travel-state%2Fadvisories#inspect) |
| [`travel-state/advisory`](../models/travel-state/advisory.md) | Look up the level and advice for one destination when you know its State Department code (GM, UK, MX) or have its travel.state.gov… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=travel-state%2Fadvisory#inspect) |
| [`travel-state/country-information`](../models/travel-state/country-information.md) | Passport, visa and vaccination requirements, emergency numbers, local-law warnings or U.S. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=travel-state%2Fcountry-information#inspect) |

## Quick start

[Preview `travel-state/advisories` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=travel-state%2Fadvisories) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "travel-state/advisories"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
