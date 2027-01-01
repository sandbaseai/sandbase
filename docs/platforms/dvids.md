# DVIDS API: 4 endpoints with pricing and code examples

Call 4 DVIDS endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`dvidshub/list-by-tag`](../models/dvidshub/list-by-tag.md) | Finding DVIDS news, imagery, videos, and releases tagged with a specific military service, operation, or topic. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=dvidshub%2Flist-by-tag#inspect) |
| [`dvidshub/list-feature-releases`](../models/dvidshub/list-feature-releases.md) | Get public defense media releases published under a DVIDS feature slug. Filter assets by media type and limit the returned result count. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=dvidshub%2Flist-feature-releases#inspect) |
| [`dvidshub/list-feed`](../models/dvidshub/list-feed.md) | Retrieving the latest Department of Defense public news articles, photos, videos, audio clips, graphics, or publications from DVIDS. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=dvidshub%2Flist-feed#inspect) |
| [`dvidshub/list-unit-releases`](../models/dvidshub/list-unit-releases.md) | Pull public media releases and metadata from a specific US military unit using a unit ID, with options to filter by media type and result… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=dvidshub%2Flist-unit-releases#inspect) |

## Quick start

[Preview `dvidshub/list-by-tag` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=dvidshub%2Flist-by-tag) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dvidshub/list-by-tag", "tag": "navy"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
