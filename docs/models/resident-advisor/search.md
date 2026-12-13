# Resident Advisor Search API: pricing, parameters and code examples

`resident-advisor/search` · data API · Resident Advisor · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

You know a name (artist, club, party, promoter, city) and need its RA id to chain into `event`, `venue`, `artist` or `events`.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "resident-advisor/search", "query": "berlin"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('resident-advisor/search', {'query': 'berlin'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("resident-advisor/search", {
  "query": "berlin"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "resident-advisor/search", sandbase.Params{
	"query": "berlin",
})
```

Same call via the path form: `POST /v1/api/resident-advisor/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum hits, default 16.  |
| `query` | string | yes | Query.  |
| `types` | array |  | RA indices to search. Default: all six.  |

## Details

Resident Advisor global search across upcoming events, venues (clubs), artists, promoters, labels and areas by name. Each hit carries its RA id and type, the RA page URL, the area and country, and for events the local date and venue.

### When to use

You know a name (artist, club, party, promoter, city) and need its RA id to chain into `event`, `venue`, `artist` or `events`.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/resident-advisor/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "berlin"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Maximum hits, default 16. |
| `query` | string | Yes | Query. |
| `types` | array<string> | No | RA indices to search. Default: all six. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 16,
  "observed_at_ms": 1797168191372,
  "query": "berlin",
  "results": [
    {
      "area_name": null,
      "country_name": "Germany",
      "date": null,
      "id": "34",
      "image_url": null,
      "name": "Berlin",
      "score": 1332,
      "source_url": "https://ra.co/guide/de/berlin",
      "type": "AREA",
      "venue_name": null,
      "venue_source_url": null
    }
  ],
  "types": [
    "EVENT"
  ]
}
```

### Notes

- Data comes from Resident Advisor through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/resident-advisor/search.json`](../../../catalog/models/resident-advisor/search.json) · Store page: https://www.sandbase.ai/model/resident-advisor/search
