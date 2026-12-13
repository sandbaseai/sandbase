# ESPN Leagues API: pricing, parameters and code examples

`espn/leagues` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Start here to discover `sport` and `league` slugs before calling scoreboard, teams, standings or search.

## Pricing

- **$0.01 per call** (USD)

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

List the sports ESPN's core API exposes (no `sport`) or every league/competition slug within one sport (`sport`), from `sports.core.api.espn.com/v2/sports[/{sport}/leagues]`. Slugs are the stable identifiers every other function takes as `sport`/`league`. Football (soccer) lists ~219 competitions (eng.1, ger.1, ger.2, ger.dfb_pokal, aut.1, esp.1, ita.1, fra.1, ned.1, por.1, usa.1, mex.1, uefa.champions, uefa.europa, uefa.europa.conf, fifa.world, ...). One request; ESPN pages at 1000 so the list is complete for every sport observed. An unknown sport is `not_found`.

### When to use

Start here to discover `sport` and `league` slugs before calling scoreboard, teams, standings or search.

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

### Notes

- Data comes from ESPN through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/leagues.json`](../../../catalog/models/espn/leagues.json) · Store page: https://www.sandbase.ai/model/espn/leagues
