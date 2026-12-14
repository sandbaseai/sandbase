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
  -d '{"model": "upspring/advertisers-similar", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upspring/advertisers-similar', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("upspring/advertisers-similar", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "upspring/advertisers-similar", sandbase.Params{
	"id": "<id>",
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

{data: advertisers, meta: {match_on, country, settings}}: closest first, in the advertisers/search row shape (without growth) plus score, rank and active_ads_in_country. meta.settings are the same_* switches actually applied. A thin market returns what it has.

### When to use

Use for lookalike advertisers in one country: a brand's direct competitors (match_on=competitors), or brands built like it in any industry for prospecting (match_on=same_profile). Narrow by same category, spend tier or traffic tier.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upspring/advertisers-similar" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "id": "<id>",
      "name": "<name>",
      "domain": "<domain>",
      "vertical": {},
      "category": {},
      "subcategories": [],
      "dominant": {},
      "geo": "<geo>",
      "active_ads": 0,
      "countries": [],
      "active_ads_by_country": {},
      "enrichment": {},
      "keywords": [],
      "score": 0,
      "rank": 0,
      "active_ads_in_country": 0
    }
  ]
}
```

### Notes

- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/advertisers-similar.json`](../../../catalog/models/upspring/advertisers-similar.json) · Store page: https://www.sandbase.ai/model/upspring/advertisers-similar
