# Particle Advertising Sponsor API: pricing, parameters and code examples

`particle/advertising-sponsor` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use to find who is buying advertising, or to go from a sponsor back to the company paying for it.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-sponsor", "id": "betterhelp.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-sponsor', {'id': 'betterhelp.com'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-sponsor", {
  "id": "betterhelp.com"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-sponsor", sandbase.Params{
	"id": "betterhelp.com",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-sponsor` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Sponsor id, or a company slug, domain, or id: a company reference aggregates across every sponsor linked to it.  |
| `since` | string |  | Only episodes published on or after this ISO 8601 date or date-time.  |
| `until` | string |  | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day.  |

## Details

The Particle Advertising Sponsor API returns advertising activity metrics for a specific sponsor, including ad counts, episode reach, and podcast reach within an optional time frame. It takes a sponsor ID, company domain, slug, or company ID as the primary identifier, along with optional start and end dates. The response also resolves the sponsor back to its parent company details.

### Use cases

- Identify the parent company associated with a podcast sponsor identifier.
- Measure the total number of podcast ad placements run by a sponsor over a specific date range.
- Calculate the unique episode reach and podcast reach for an active advertising brand.
- Determine when a sponsor was first and most recently detected buying podcast ads.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-sponsor" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "betterhelp.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Sponsor id, or a company slug, domain, or id: a company reference aggregates across every sponsor linked to it. |
| `since` | string | No | Only episodes published on or after this ISO 8601 date or date-time. |
| `until` | string | No | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ad_count": 32369,
  "company": {
    "domain": "betterhelp.com",
    "id": "betterhelp.com",
    "name": "BetterHelp",
    "slug": "betterhelp"
  },
  "episode_reach": 27726,
  "first_seen_at": "2026-02-26T00:05:00Z",
  "id": "5ReBdrccgEVGnFdHLv4gg8",
  "last_seen_at": "2026-12-14T15:00:00Z",
  "name": "BetterHelp",
  "podcast_reach": 2745
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | Unique identifier for the sponsor entity. |
| `name` | Display name of the sponsor. |
| `ad_count` | Total count of ad spots detected for this sponsor within the specified timeframe. |
| `episode_reach` | Total number of unique podcast episodes containing ads from this sponsor. |
| `podcast_reach` | Total number of unique podcast shows featuring ads from this sponsor. |
| `first_seen_at` | ISO 8601 timestamp representing the earliest detected advertisement for this sponsor. |
| `last_seen_at` | ISO 8601 timestamp representing the most recently detected advertisement for this sponsor. |
| `company.id` | Unique identifier or domain representing the parent company paying for the sponsorships. |
| `company.name` | Name of the parent company associated with the sponsor. |
| `company.domain` | Primary web domain of the parent company. |

### Notes

- The `id` parameter accepts a sponsor ID, company slug, domain, or company ID; passing a company reference aggregates stats across all sponsors mapped to it.
- The `since` and `until` parameters accept ISO 8601 date strings or date-times, with bare dates covering the entire UTC day.
- To find the specific podcast shows where a sponsor runs campaigns, query [particle/advertising-sponsor-shows](/apis/particle/advertising-sponsor-shows).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-sponsor.json`](../../../catalog/models/particle/advertising-sponsor.json) · Store page: https://www.sandbase.ai/model/particle/advertising-sponsor
