# Particle Rankings Countries API: pricing, parameters and code examples

`particle/rankings-countries` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use to find the country codes the chart capabilities take.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/rankings-countries"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/rankings-countries', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/rankings-countries", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/rankings-countries", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/rankings-countries` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum records to return. Omit for all of them.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `source` | string |  | Ranking source platform.  |

## Details

The Particle Rankings Countries API retrieves a list of all countries that currently track chart data across supported ranking platforms. It accepts optional filter parameters including a platform identifier, a maximum record limit, and a cursor for pagination. When called with no parameters, it returns all available countries.

### Use cases

- Discover valid two-letter country codes to supply as parameters in chart ranking queries.
- Verify whether a specific country tracks rankings on a given platform like Apple or Spotify.
- Populate regional dropdown menus for podcast analytics and ranking dashboards.
- Audit the volume of active chart feeds supported per country.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/rankings-countries" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `source` | string | No | Ranking source platform. |
| `limit` | number | No | Maximum records to return. Omit for all of them. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "code": "au",
      "current_chart_count": 129,
      "name": "Australia",
      "sources": [
        "apple"
      ]
    }
  ],
  "has_more": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[]` | The list of country records containing active ranking chart information. |
| `data[].code` | The two-letter lowercase country code, such as 'au' or 'br'. |
| `data[].name` | The standard English display name of the country. |
| `data[].current_chart_count` | The total number of active ranking charts currently tracked for this country. |
| `data[].sources[]` | A platform name offering charts in this country, such as 'apple' or 'spotify'. |
| `has_more` | A boolean indicating whether additional records exist beyond the current page. |

### Notes

- Omit the limit parameter to return all supported countries in a single request.
- Pagination uses an opaque cursor string; repeat the original query filters when passing a cursor to fetch the next page.
- The country code values obtained here can be passed into [particle/rankings-charts](/apis/particle/rankings-charts) to query country-specific chart rankings.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/rankings-countries.json`](../../../catalog/models/particle/rankings-countries.json) · Store page: https://www.sandbase.ai/model/particle/rankings-countries
