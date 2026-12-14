# Resident Advisor Search API: pricing, parameters and code examples

`resident-advisor/search` · data API · Resident Advisor · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You know a name (artist, club, party, promoter, city) and need its RA id to chain into `event`, `venue`, `artist` or `events`.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API searches Resident Advisor's global database for events, venues, artists, promoters, labels, and geographic areas matching a text query. It returns a ranked list of entities containing their RA identifier, entity type, name, country, and web URL. Requests require a search query string and accept optional filters for entity types and result counts.

### Use cases

- Resolving an artist's stage name to an RA artist ID for fetching profile details.
- Finding the RA venue ID of a nightclub by its name to query upcoming club nights.
- Locating a city's area ID to monitor regional event calendars.
- Retrieving event URLs and dates for upcoming parties matching a specific title.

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

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of search results returned in the response array. |
| `observed_at_ms` | The Unix timestamp in milliseconds when the search query was executed. |
| `query` | The raw search text string submitted in the request. |
| `types[]` | The list of entity index categories included in the search query. |
| `results[].id` | The unique Resident Advisor identifier for the entity, represented as a string. |
| `results[].name` | The primary display name of the event, venue, artist, promoter, label, or area. |
| `results[].type` | The entity classification, such as AREA, VENUE, PROMOTER, ARTIST, or EVENT. |
| `results[].score` | The numeric relevance ranking score calculated for the search match. |
| `results[].source_url` | The canonical web URL for the entity's page on Resident Advisor. |
| `results[].country_name` | The country where the entity or event is located, or null if unassigned. |

### Notes

- Results return a default limit of 16 items unless overridden by the `limit` request parameter.
- You can restrict search results using the `types` array parameter to target indices like `EVENT`, `CLUB`, or `ARTIST`.
- Resolved IDs from results can be chained directly into [resident-advisor/artist](/apis/resident-advisor/artist), [resident-advisor/venue](/apis/resident-advisor/venue), or [resident-advisor/event](/apis/resident-advisor/event).
- Data comes from Resident Advisor and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/resident-advisor/search.json`](../../../catalog/models/resident-advisor/search.json) · Store page: https://www.sandbase.ai/model/resident-advisor/search
