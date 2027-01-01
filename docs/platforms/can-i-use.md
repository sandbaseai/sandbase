# Can I use API: 5 endpoints with pricing and code examples

Call 5 Can I use endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`caniuse/get-feature`](../models/caniuse/get-feature.md) | Check browser compatibility, Baseline status, and adoption share for a specific feature_id or caniuse.com URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=caniuse%2Fget-feature#inspect) |
| [`caniuse/get-feature-resources`](../models/caniuse/get-feature-resources.md) | Inspect specifications, polyfills, articles, and known browser issues for a Can I use feature ID. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=caniuse%2Fget-feature-resources#inspect) |
| [`caniuse/get-region-usage`](../models/caniuse/get-region-usage.md) | Get browser market share statistics and version adoption percentages by country using a two-letter ISO-3166 alpha-2 region code. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=caniuse%2Fget-region-usage#inspect) |
| [`caniuse/list-news`](../models/caniuse/list-news.md) | See recently added features and announcements on caniuse.com. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=caniuse%2Flist-news#inspect) |
| [`caniuse/search-features`](../models/caniuse/search-features.md) | Find Can I use feature IDs matching a CSS, HTML, or JavaScript feature query before calling get_feature. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=caniuse%2Fsearch-features#inspect) |

## Quick start

[Preview `caniuse/get-feature` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=caniuse%2Fget-feature) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "caniuse/get-feature", "feature_id": "css-grid"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
