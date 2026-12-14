# Adyntel Google Keywords API: pricing, parameters and code examples

`adyntel/google-keywords` · data API · Adyntel · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.112 per call · **Modes:** sync

Compare paid and organic keyword counts, traffic, budget, and CPC for one domain.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.112)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "adyntel/google-keywords", "company_domain": "nike.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('adyntel/google-keywords', {'company_domain': 'nike.com'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("adyntel/google-keywords", {
  "company_domain": "nike.com"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "adyntel/google-keywords", sandbase.Params{
	"company_domain": "nike.com",
})
```

Same call via the path form: `POST /v1/api/adyntel/google-keywords` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Must be 1. Omit it to return 1.  |
| `language` | string |  | Language name for the overview. Omit it to return English.  |
| `company_domain` | string | yes | Company hostname, such as tesla.com.  |

## Details

This API returns an aggregated overview of Google Search keyword metrics for a specific domain, broken down into organic and paid search performance. Responses include total keyword counts, estimated traffic, position bracket distributions, and estimated advertising spend and cost-per-click for paid keywords. Requests require a target company domain, with optional settings for language and result limits.

### Use cases

- Compare a domain's organic search traffic volume directly against its paid search traffic.
- Monitor ranking volatility by tracking counts of new, rising, and falling search keywords.
- Estimate a competitor's Google Search advertising spend and average cost-per-click.
- Evaluate what percentage of a domain's search presence occupies top positions versus lower result tiers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/adyntel/google-keywords" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_domain": "nike.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_domain` | string | Yes | Company hostname, such as tesla.com. |
| `language` | string | No | Language name for the overview. Omit it to return English. |
| `limit` | number | No | Must be 1. Omit it to return 1. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "organic": {
    "count": 1743110,
    "estimated_traffic": 39211236,
    "is_down": 362140,
    "is_lost": 0,
    "is_new": 856538,
    "is_up": 321458,
    "pos_1": 469907,
    "pos_11_20": 290028,
    "pos_21_30": 190530,
    "pos_2_3": 193770,
    "pos_31_40": 116966,
    "pos_41_50": 64192,
    "pos_4_10": 323730,
    "pos_51_60": 34357,
    "pos_61_70": 21560,
    "pos_71_80": 16696,
    "pos_81_90": 12993,
    "pos_91_100": 8381
  },
  "organic_percentages": {
    "is_down": 20.78,
    "is_lost": 0,
    "is_new": 49.14,
    "is_up": 18.44,
    "pos_1": 26.96,
    "pos_11_20": 16.64,
    "pos_21_30": 10.93,
    "pos_2_3": 11.12,
    "pos_31_40": 6.71,
    "pos_41_50": 3.68,
    "pos_4_10": 18.57,
    "pos_51_60": 1.97,
    "pos_61_70": 1.24,
    "pos_71_80": 0.96,
    "pos_81_90": 0.75,
    "pos_91_100": 0.48
  },
  "paid": {
    "count": 552,
    "estimated_ad_budget": 57824,
    "estimated_avg_cpc": 0.29,
    "estimated_traffic": 201943,
    "is_down": 5,
    "is_lost": 0,
    "is_new": 542,
    "is_up": 4,
    "pos_1": 516,
    "pos_11_20": 0,
    "pos_21_30": 0,
    "pos_2_3": 32,
    "pos_31_40": 0,
    "pos_41_50": 0,
    "pos_4_10": 4,
    "pos_51_60": 0,
    "pos_61_70": 0,
    "pos_71_80": 0,
    "pos_81_90": 0,
    "pos_91_100": 0
  },
  "paid_percentages": {
    "is_down": 0.91,
    "is_lost": 0,
    "is_new": 98.19,
    "is_up": 0.72,
    "pos_1": 93.48,
    "pos_11_20": 0,
    "pos_21_30": 0,
    "pos_2_3": 5.8,
    "pos_31_40": 0,
    "pos_41_50": 0,
    "pos_4_10": 0.72,
    "pos_51_60": 0,
    "pos_61_70": 0,
    "pos_71_80": 0,
    "pos_81_90": 0,
    "pos_91_100": 0
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `organic.count` | Total count of organic search keywords for which the domain ranks. |
| `organic.estimated_traffic` | Estimated total search visits generated by the domain's organic keyword rankings. |
| `organic.pos_1` | Number of organic search keywords where the domain holds the first position. |
| `organic_percentages.is_new` | Percentage of the domain's organic keywords that are newly detected. |
| `paid.count` | Total count of keywords targeted by the domain through paid search ads. |
| `paid.estimated_ad_budget` | Estimated total advertising spend allocated to paid search campaigns. |
| `paid.estimated_avg_cpc` | Estimated average cost per click for paid search placements. |
| `paid.estimated_traffic` | Estimated search visits generated from the domain's paid Google ads. |
| `paid_percentages.pos_1` | Percentage of paid search ads that appear in the top ad position. |

### Notes

- Pass a clean domain hostname in company_domain without protocol prefixes or URL paths (for example, nike.com).
- The limit parameter only accepts the value 1, as the endpoint produces a single overview record per domain.
- The API returns HTTP 204 if no keyword tracking data exists for the requested domain.
- To review specific ad creatives and campaign copy, use [adyntel/google-ads](/apis/adyntel/google-ads).
- Data comes from Adyntel and is returned as the source publishes it.

### Pricing

$0.112 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/adyntel/google-keywords.json`](../../../catalog/models/adyntel/google-keywords.json) · Store page: https://www.sandbase.ai/model/adyntel/google-keywords
