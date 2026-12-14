# Upspring Advertisers by Domain API: pricing, parameters and code examples

`upspring/advertisers-by-domain` · data API · Upspring · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.1 per call · **Modes:** sync

Use when all you have is a company's website: resolves it to one advertiser and returns the same brief as advertisers/brief, including its spend and traffic scale tiers, their percentile ranks and grades per country.

## Pricing

- **$0.1 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upspring/advertisers-by-domain", "domain": "<domain>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upspring/advertisers-by-domain', {'domain': '<domain>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("upspring/advertisers-by-domain", {
  "domain": "<domain>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "upspring/advertisers-by-domain", sandbase.Params{
	"domain": "<domain>",
})
```

Same call via the path form: `POST /v1/api/upspring/advertisers-by-domain` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sync` | string |  | true (default) waits a few seconds for a brand Upspring has to fetch; false answers pending at once.  |
| `domain` | string | yes | Company domain or URL, for example mudwtr.com; normalized to the root domain.  |
| `country` | string |  | ISO country code, for example US or GB (UK reads as GB): match the domain in that market. Omit for all countries.  |
| `include` | string |  | ads also returns the advertiser's newest ads as ads (some may be raw while it refreshes).  |

## Details

{data: brief}. status is ready, pending (partial: poll again after refetch_after seconds) or unavailable (minimal {domain, status}, not charged). Fields of a ready brief can still fill in over time. A pending answer is {domain, status, refetch_after}. With include=ads it adds ads and, while pending, retry_after_seconds.

### When to use

Use when all you have is a company's website: resolves it to one advertiser and returns the same brief as advertisers/brief, including its spend and traffic scale tiers, their percentile ranks and grades per country. Add country to match in one market and include=ads for its newest ads. Never 404s; a domain Upspring cannot source answers status unavailable and is not charged.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upspring/advertisers-by-domain" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"domain": "<domain>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `domain` | string | Yes | Company domain or URL, for example mudwtr.com; normalized to the root domain. |
| `sync` | string | No | true (default) waits a few seconds for a brand Upspring has to fetch; false answers pending at once. |
| `country` | string | No | ISO country code, for example US or GB (UK reads as GB): match the domain in that market. Omit for all countries. |
| `include` | string | No | ads also returns the advertiser's newest ads as ads (some may be raw while it refreshes). |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "id": "<id>",
    "name": "<name>",
    "status": "<status>",
    "refetch_after": 0,
    "domain": "<domain>",
    "vertical": {},
    "category": {},
    "summary": {},
    "enrichment": {},
    "grades_by_country": {},
    "countries": [],
    "active_ads_by_country": {},
    "business_profile": {},
    "keywords": {},
    "landing_page_types": [],
    "marketing_stack": {},
    "social": {},
    "reddit": {},
    "signals": {},
    "hook_themes": [],
    "top_ads": [],
    "ads": []
  }
}
```

### Notes

- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.1 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/advertisers-by-domain.json`](../../../catalog/models/upspring/advertisers-by-domain.json) · Store page: https://www.sandbase.ai/model/upspring/advertisers-by-domain
