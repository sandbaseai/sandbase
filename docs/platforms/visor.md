# Visor API: 14 endpoints with pricing and code examples

Call 14 Visor endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`visor/dealers-get`](../models/visor/dealers-get.md) | Read one dealer by dealer_id. | [variable (reference: $0.2)](https://sandbaseai.github.io/cli/?model=visor%2Fdealers-get#inspect) |
| [`visor/dealers-listings`](../models/visor/dealers-listings.md) | List one dealer's listings (base fields). | [variable (reference: $0.2)](https://sandbaseai.github.io/cli/?model=visor%2Fdealers-listings#inspect) |
| [`visor/dealers-search`](../models/visor/dealers-search.md) | Find dealers by state, make, group, or words in the name. | [variable (reference: $0.2)](https://sandbaseai.github.io/cli/?model=visor%2Fdealers-search#inspect) |
| [`visor/listings-search`](../models/visor/listings-search.md) | Search one page of US dealer listings (base fields). | [variable (reference: $0.2)](https://sandbaseai.github.io/cli/?model=visor%2Flistings-search#inspect) |
| [`visor/search-understand`](../models/visor/search-understand.md) | Parse shopper text such as awd hybrid suv under 40k near 43017 into listing filters. | [variable (reference: $0.2)](https://sandbaseai.github.io/cli/?model=visor%2Fsearch-understand#inspect) |
| [`visor/specs-configuration`](../models/visor/specs-configuration.md) | Read one configuration's attributes, options, and colors. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=visor%2Fspecs-configuration#inspect) |
| [`visor/specs-make`](../models/visor/specs-make.md) | Read one make's models and the years each model spans. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=visor%2Fspecs-make#inspect) |
| [`visor/specs-model`](../models/visor/specs-model.md) | Read one model's years, with trim and configuration counts. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=visor%2Fspecs-model#inspect) |
| [`visor/specs-resolve`](../models/visor/specs-resolve.md) | Turn text such as 2026 F-150 Lariat into ranked OpenSpec spec_refs. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=visor%2Fspecs-resolve#inspect) |
| [`visor/specs-trim`](../models/visor/specs-trim.md) | Read one trim's configurations, options, and colors. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=visor%2Fspecs-trim#inspect) |
| [`visor/specs-year`](../models/visor/specs-year.md) | Read one model year's trims, configurations, options, and colors. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=visor%2Fspecs-year#inspect) |
| [`visor/vins-decode`](../models/visor/vins-decode.md) | Decode any 17-character VIN (beta), including vehicles Visor never listed: OpenSpec spec_ref, candidates, build, and base pricing. | [variable (reference: $0.2)](https://sandbaseai.github.io/cli/?model=visor%2Fvins-decode#inspect) |
| [`visor/vins-lookup`](../models/visor/vins-lookup.md) | Read a vehicle by VIN (base fields): status, build, and the latest known listing including title_status and vhr_url when present. | [variable (reference: $0.2)](https://sandbaseai.github.io/cli/?model=visor%2Fvins-lookup#inspect) |
| [`visor/vins-timeline`](../models/visor/vins-timeline.md) | Read the dated observations Visor holds for one VIN (beta, partial coverage, not a vehicle history report): build month, dealer stays,… | [variable (reference: $0.2)](https://sandbaseai.github.io/cli/?model=visor%2Fvins-timeline#inspect) |

## Quick start

[Preview `visor/dealers-get` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=visor%2Fdealers-get) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "visor/dealers-get", "dealer_id": "2eae5043-3186-487d-89b8-bcdbdcb7f2ea"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
