# Upspring Advertisers Similar API: pricing, parameters and code examples

`upspring/advertisers-similar` · data API · Upspring · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for lookalike advertisers in one country: a brand's direct competitors (match_on=competitors), or brands built like it in any industry for prospecting (match_on=same_profile).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upspring/advertisers-similar", "id": "101077004856501"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upspring/advertisers-similar', {'id': '101077004856501'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("upspring/advertisers-similar", {
  "id": "101077004856501"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "upspring/advertisers-similar", sandbase.Params{
	"id": "101077004856501",
})
```

Same call via the path form: `POST /v1/api/upspring/advertisers-similar` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Advertiser id from advertisers/search, advertisers/by-domain or an ad's advertiser.id. It is the brand's Facebook page id.  |
| `limit` | number |  | Advertisers to return, 1 to 25. Default 10.  |
| `country` | string |  | ISO country code of the market to match in; every result has active ads there. Defaults to US when the advertiser runs ads there, else its main market.  |
| `match_on` | string |  | competitors (default): same industry, selling the same thing to the same audience. same_profile: built like this one (business model, scale, way of selling) in any industry, for prospecting.  |
| `same_category` | string |  | Only advertisers in this one's category. Default false.  |
| `same_industry` | string |  | Only advertisers in this one's vertical. Default true for competitors, false for same_profile.  |
| `same_spend_tier` | string |  | Only advertisers with the same spend grade. Default false; ignored when this one has no spend grade.  |
| `same_traffic_tier` | string |  | Only advertisers with the same traffic grade. Default false; ignored when this one has no traffic grade.  |

## Details

The Upspring Advertisers Similar API returns a ranked list of lookalike advertisers based on a source brand's profile or industry positioning. It requires a target advertiser ID (such as a Facebook page ID) and allows filtering by similarity strategy, country, category, and scale metrics. Every returned brand includes advertising volumes, taxonomy classifications, and estimated traffic and spend tiers.

### Use cases

- Identify direct product competitors advertising in a specific geographic market.
- Prospect for brands that share a similar operational scale and marketing angle outside your industry.
- Benchmark active ad volumes and estimated ad spend against immediate category peers.
- Discover competitor ad strategies by extracting lookalike IDs for downstream ad intelligence searches.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upspring/advertisers-similar" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "101077004856501"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Advertiser id from advertisers/search, advertisers/by-domain or an ad's advertiser.id. It is the brand's Facebook page id. |
| `match_on` | string | No | competitors (default): same industry, selling the same thing to the same audience. same_profile: built like this one (business model, scale, way of selling) in any industry, for prospecting. |
| `country` | string | No | ISO country code of the market to match in; every result has active ads there. Defaults to US when the advertiser runs ads there, else its main market. |
| `same_industry` | string | No | Only advertisers in this one's vertical. Default true for competitors, false for same_profile. |
| `same_category` | string | No | Only advertisers in this one's category. Default false. |
| `same_spend_tier` | string | No | Only advertisers with the same spend grade. Default false; ignored when this one has no spend grade. |
| `same_traffic_tier` | string | No | Only advertisers with the same traffic grade. Default false; ignored when this one has no traffic grade. |
| `limit` | number | No | Advertisers to return, 1 to 25. Default 10. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "active_ads": 182,
      "active_ads_by_country": {
        "ALL": 182,
        "US": 112
      },
      "active_ads_in_country": 112,
      "category": {
        "id": "functional_drinks",
        "label": "Functional Drinks"
      },
      "countries": [
        "US"
      ],
      "domain": "gtslivingfoods.com",
      "dominant": {
        "archetype": {
          "id": "the_functional_benefit",
          "label": "The Functional Benefit"
        },
        "mechanism": {
          "id": "demonstration_as_claim",
          "label": "Demonstration-as-claim"
        },
        "persona": {
          "id": "the_health_sipper",
          "label": "The Health Sipper"
        }
      },
      "enrichment": {
        "site_rank": {
          "bucket": 500000,
          "country": "US"
        },
        "spend": {
          "estimated": true,
          "floor": "≥ $35K/mo",
          "grade": "C"
        },
        "spend_confidence": "high",
        "spend_percentile": {
          "label": "Top 10%",
          "peer_group": "US beverages"
        },
        "traffic": {
          "estimated": true,
          "floor": "≥ 75K/mo",
          "grade": "C"
        },
        "traffic_confidence": "high",
        "traffic_percentile": null
      },
      "geo": "global",
      "id": "177795259015",
      "keywords": [
        "kombucha"
      ],
      "name": "GT's Living Foods",
      "rank": 1,
      "score": 0.62,
      "subcategories": [],
      "vertical": {
        "id": "beverages",
        "label": "Beverages"
      }
    }
  ],
  "meta": {
    "country": "US",
    "match_on": "competitors",
    "settings": {
      "same_category": false,
      "same_industry": true,
      "same_spend_tier": false,
      "same_traffic_tier": false
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].id` | The unique advertiser identifier, corresponding to the brand's Facebook page ID. |
| `data[].name` | The display name of the lookalike advertiser. |
| `data[].score` | Similarity score between 0 and 1 indicating how closely the advertiser matches the source brand. |
| `data[].rank` | The 1-based similarity rank order, where 1 is the closest match. |
| `data[].active_ads_in_country` | Count of active ads run by this advertiser specifically in the queried country market. |
| `data[].dominant.archetype.label` | The primary creative framing or marketing archetype identified across the advertiser's ads. |
| `data[].enrichment.spend.grade` | Letter grade reflecting the advertiser's estimated monthly ad spend bracket. |
| `data[].enrichment.traffic.floor` | Minimum estimated monthly web traffic volume string, such as '>= 75K/mo'. |
| `meta.match_on` | The matching strategy applied, either 'competitors' for direct peers or 'same_profile' for model lookalikes. |
| `meta.settings` | An object detailing the boolean constraint flags active during the similarity match. |

### Notes

- Use advertiser IDs retrieved from [upspring/advertisers-search](/apis/upspring/advertisers-search) or [upspring/advertisers-by-domain](/apis/upspring/advertisers-by-domain) for the `id` parameter.
- The `limit` parameter controls how many advertisers are returned, accepting integers from 1 to 25 with a default of 10.
- When `country` is omitted, the search defaults to 'US' if the advertiser runs campaigns there, otherwise falling back to their primary market.
- Filters such as `same_spend_tier` and `same_traffic_tier` are ignored if the source advertiser lacks grade estimations.
- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/advertisers-similar.json`](../../../catalog/models/upspring/advertisers-similar.json) · Store page: https://www.sandbase.ai/model/upspring/advertisers-similar
