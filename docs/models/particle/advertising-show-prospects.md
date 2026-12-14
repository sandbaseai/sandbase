# Particle Advertising Show Prospects API: pricing, parameters and code examples

`particle/advertising-show-prospects` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use as a prospecting list for a show selling its own inventory: who buys shows like mine and has not bought me.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-show-prospects", "id": "the-daily"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-show-prospects', {'id': 'the-daily'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-show-prospects", {
  "id": "the-daily"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-show-prospects", sandbase.Params{
	"id": "the-daily",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-show-prospects` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `include` | string |  | Optional sections, comma-separated: via for the related shows that run each sponsor; contacts for up to three people at the sponsor's company likely to own the decision.  |
| `min_score` | number |  | Only recommendations at or above this score; band is the recommended filter.  |
| `active_since` | string |  | Only sponsors whose most recent ad across the related shows is on or after this date.  |
| `exclude_top_advertisers` | number |  | Drop the N most active advertisers corpus-wide, which every list already names.  |

## Details

The Particle Advertising Show Prospects API returns a ranked list of prospective advertisers that buy ad inventory on shows related to a target podcast, but have not yet advertised on the target show itself. The endpoint requires a target podcast identifier, such as a slug, Particle ID, or Apple collection ID, and ranks candidates by show relatedness, spending, and recency. Results will be empty if the related shows set for the target podcast has not been computed yet.

### Use cases

- Generate targeted outbound ad sales prospect lists for podcast ad sales teams.
- Identify brand advertisers that actively sponsor competing or adjacent podcasts in the same category.
- Filter prospective show sponsors based on recent ad spend activity across related shows.
- Retrieve key company profiles and optional contact details for potential podcast sponsors.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-show-prospects" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "the-daily"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `include` | string | No | Optional sections, comma-separated: via for the related shows that run each sponsor; contacts for up to three people at the sponsor's company likely to own the decision. |
| `min_score` | number | No | Only recommendations at or above this score; band is the recommended filter. |
| `active_since` | string | No | Only sponsors whose most recent ad across the related shows is on or after this date. |
| `exclude_top_advertisers` | number | No | Drop the N most active advertisers corpus-wide, which every list already names. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "band": "strong",
      "last_ad_at": "2026-12-14T10:00:00Z",
      "score": 0.9999999940111552,
      "shared_show_count": 29,
      "sponsor": {
        "company": {
          "description": "Odoo develops and sells an open-source suite of integrated business management applications, including enterprise resource planning (ERP) and customer relati...",
          "domain": "odoo.com",
          "id": "odoo.com",
          "name": "Odoo",
          "slug": "odoo-g-1ywpnndvp"
        },
        "id": "1IRvVHk0Ksn784tPYk7Q1w",
        "name": "Odoo"
      },
      "total_ads": 2451
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque string used to retrieve the next page of results. |
| `has_more` | A boolean indicating whether additional prospect records are available. |
| `data[].band` | A categorical qualification label for the recommendation strength, such as 'strong'. |
| `data[].last_ad_at` | An ISO 8601 UTC timestamp indicating when the sponsor last ran an ad on one of the related shows. |
| `data[].score` | A floating-point numerical score representing the advertiser's match strength based on relatedness, spend, and recency. |
| `data[].shared_show_count` | The total number of related shows where this sponsor has purchased ad placements. |
| `data[].total_ads` | The total count of ad placements detected for this sponsor across the related show network. |
| `data[].sponsor.id` | The unique Particle identifier for the sponsor entity. |
| `data[].sponsor.name` | The display name of the sponsor. |
| `data[].sponsor.company.domain` | The primary web domain of the sponsor's company. |

### Notes

- The `id` parameter accepts a Particle ID, an Apple collection ID, or a podcast slug taken directly from previous API responses; hand-crafted slugs will return a 404 error.
- Pagination is handled using the opaque `cursor` string and `has_more` flag; subsequent requests must supply the cursor alongside identical filter parameters.
- Use the `include` parameter to fetch decision-maker contacts or to list the specific related shows running each sponsor, which can also be inspected via [particle/podcasts-show-related](/apis/particle/podcasts-show-related).
- To review existing sponsors already running on the show, query [particle/advertising-show-sponsors](/apis/particle/advertising-show-sponsors).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-show-prospects.json`](../../../catalog/models/particle/advertising-show-prospects.json) · Store page: https://www.sandbase.ai/model/particle/advertising-show-prospects
