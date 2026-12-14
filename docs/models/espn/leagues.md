# ESPN Leagues API: pricing, parameters and code examples

`espn/leagues` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Start here to discover `sport` and `league` slugs before calling scoreboard, teams, standings or search.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/leagues"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/leagues', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/leagues", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/leagues", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/espn/leagues` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sport` | string |  | ESPN sport slug, e.g. football, soccer, basketball, baseball, hockey (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$.  |

## Details

The ESPN Leagues API returns all available sport identifiers, or all league and tournament slugs within a specified sport. It accepts an optional sport slug parameter to narrow results to a single sport, or no parameters to list all top-level sports. The resulting slugs provide the standard identifiers required by downstream endpoints.

### Use cases

- Discover valid sport and league slugs before querying downstream statistics and scoreboard endpoints.
- Enumerate all international soccer leagues and tournaments supported by the platform.
- Populate sport and league filter options dynamically within a sports dashboard.
- Map internal league identifiers to standard ESPN league slugs in a data pipeline.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/leagues" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `sport` | string | No | ESPN sport slug, e.g. football, soccer, basketball, baseball, hockey (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 17,
  "items": [
    {
      "api_url": "https://sports.core.api.espn.com/v2/sports/australian-football?lang=en&region=us",
      "kind": "sport",
      "slug": "australian-football",
      "sport": "australian-football"
    }
  ],
  "observed_at_ms": 1797150543221,
  "page": 1,
  "page_count": 1,
  "sport": null,
  "total": 17
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of items returned in the current response page. |
| `items[]` | The list of sport or league resource objects. |
| `items[].api_url` | The direct core API URL pointing to the specific sport or league resource. |
| `items[].kind` | The type of resource represented by the item, such as sport. |
| `items[].slug` | The stable text slug representing the sport or league identifier. |
| `items[].sport` | The sport identifier associated with the item. |
| `observed_at_ms` | The Unix timestamp in milliseconds when the response was retrieved. |
| `page` | The current page number of the returned result set. |
| `total` | The total number of available items across all pages. |

### Notes

- Omit the sport parameter to list all top-level sports, or provide a sport slug (matching ^[a-z][a-z0-9-]*$) to fetch its constituent competitions.
- The underlying source returns up to 1,000 items per request, so all sports or leagues for a sport are typically returned on page 1.
- Passing an unrecognized sport slug results in a not_found response.
- Use the retrieved slugs to query league-specific details like rosters in [espn/roster](/apis/espn/roster) or schedules in [espn/team-schedule](/apis/espn/team-schedule).
- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/leagues.json`](../../../catalog/models/espn/leagues.json) · Store page: https://www.sandbase.ai/model/espn/leagues
