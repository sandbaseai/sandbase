# UK Health and Safety Executive API: 4 endpoints with pricing and code examples

Call 4 UK Health and Safety Executive endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`hse-gov-uk/get-press-release`](../models/hse-gov-uk/get-press-release.md) | Retrieving the complete text and publication metadata of a specific HSE press release or prosecution notice. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=hse-gov-uk%2Fget-press-release#inspect) |
| [`hse-gov-uk/get-safety-bulletin`](../models/hse-gov-uk/get-safety-bulletin.md) | Retrieving the full hazard description, required actions, and legal guidance of a specific HSE safety notice. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=hse-gov-uk%2Fget-safety-bulletin#inspect) |
| [`hse-gov-uk/list-press-releases`](../models/hse-gov-uk/list-press-releases.md) | Monitoring UK workplace safety prosecutions, enforcement announcements, and HSE media releases. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=hse-gov-uk%2Flist-press-releases#inspect) |
| [`hse-gov-uk/list-safety-bulletins`](../models/hse-gov-uk/list-safety-bulletins.md) | Checking recent or archived UK workplace safety bulletins, equipment hazard alerts, and affected industries. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=hse-gov-uk%2Flist-safety-bulletins#inspect) |

## Quick start

[Preview `hse-gov-uk/get-press-release` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=hse-gov-uk%2Fget-press-release) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hse-gov-uk/get-press-release", "id": 8963}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
