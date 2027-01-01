# NASA FIRMS API: 3 endpoints with pricing and code examples

Call 3 NASA FIRMS endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`firms-modaps-eosdis-nasa/fires-area`](../models/firms-modaps-eosdis-nasa/fires-area.md) | Current hotspots around one place (an air base, a city, a park) rather than a whole file. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=firms-modaps-eosdis-nasa%2Ffires-area#inspect) |
| [`firms-modaps-eosdis-nasa/records-list`](../models/firms-modaps-eosdis-nasa/records-list.md) | Collect every current detection of a sensor for a window and region; walk regions instead of Global to keep 7d files small. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=firms-modaps-eosdis-nasa%2Frecords-list#inspect) |
| [`firms-modaps-eosdis-nasa/source-status`](../models/firms-modaps-eosdis-nasa/source-status.md) | Before paging a file with records_list, or on a schedule, to see whether a file was republished (sha256 changed) without downloading it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=firms-modaps-eosdis-nasa%2Fsource-status#inspect) |

## Quick start

[Preview `firms-modaps-eosdis-nasa/fires-area` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=firms-modaps-eosdis-nasa%2Ffires-area) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "firms-modaps-eosdis-nasa/fires-area", "area": "46.0,29.0,50.0,32.0", "source": "VIIRS_SNPP_NRT"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
