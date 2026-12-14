# Particle Advertising Co Occurrence API: pricing, parameters and code examples

`particle/advertising-co-occurrence` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for who a sponsor shares ad breaks with: the advertisers that buy the same inventory.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-co-occurrence"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-co-occurrence', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-co-occurrence", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-co-occurrence", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/advertising-co-occurrence` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `company_id` | string |  | Only pairs involving this company, by id, domain or entity slug.  |
| `sponsor_id` | string |  | Only pairs involving this sponsor.  |

## Details

This API returns pairs of advertisers that frequently appear within the same podcast episodes, along with counts of their shared episodes and shows. It requires either a sponsor identifier or a company identifier (domain, slug, or ID) to define the anchor advertiser. Results support cursor-based pagination.

### Use cases

- Identify competing advertisers purchasing placement across the same podcast episodes.
- Discover new podcast inventory by examining where frequent co-sponsors buy ads.
- Assess ad break adjacency to see which brands commonly share space with a specific sponsor.
- Map media-buying overlaps between brands targeting the same podcast audience demographics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-co-occurrence" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_id": "betterhelp.com", "limit": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `sponsor_id` | string | No | Only pairs involving this sponsor. |
| `company_id` | string | No | Only pairs involving this company, by id, domain or entity slug. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCE",
  "data": [
    {
      "shared_episodes": 3086,
      "shared_podcasts": 548,
      "sponsor_a": {
        "company": {
          "description": "Company",
          "domain": "betterhelp.com",
          "id": "betterhelp.com",
          "name": "BetterHelp",
          "slug": "betterhelp"
        },
        "id": "5ReBdrccgEVGnFdHLv4gg8",
        "name": "BetterHelp"
      },
      "sponsor_b": {
        "company": {
          "description": "Progressive underwrites private and commercial auto insurance and specialty lines; it has almost 24 million personal auto policies in force and is one of the...",
          "domain": "progressive.com",
          "id": "progressive.com",
          "image_url": "https://storage.googleapis.com/uploads.mongoosehq.com/tickers/PGR_icon.png",
          "name": "Progressive Corporation",
          "slug": "progressive-corporation"
        },
        "id": "6Smqn0RtD1uCxWDbm7h4mj",
        "name": "Progressive"
      }
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque string used to retrieve the next page of results. |
| `has_more` | A boolean indicating whether more pages of results are available. |
| `data[].shared_episodes` | The total number of podcast episodes in which both sponsors appeared. |
| `data[].shared_podcasts` | The total number of unique podcast shows in which both sponsors appeared. |
| `data[].sponsor_a.id` | The unique identifier of the queried primary sponsor. |
| `data[].sponsor_a.company.domain` | The website domain of the primary sponsor's parent company. |
| `data[].sponsor_b.id` | The unique identifier of the co-occurring sponsor. |
| `data[].sponsor_b.name` | The name of the co-occurring sponsor. |
| `data[].sponsor_b.company.domain` | The website domain of the co-occurring sponsor's parent company. |

### Notes

- The `company_id` parameter accepts a domain (such as `betterhelp.com`), an internal entity ID, or an entity slug.
- Pagination is handled using the opaque `cursor` parameter; pass the returned cursor value along with the original request filters to retrieve the next page.
- To view the individual podcasts an advertiser sponsors, query [particle/advertising-sponsor-shows](/apis/particle/advertising-sponsor-shows) or [particle/advertising-company-shows](/apis/particle/advertising-company-shows).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-co-occurrence.json`](../../../catalog/models/particle/advertising-co-occurrence.json) · Store page: https://www.sandbase.ai/model/particle/advertising-co-occurrence
