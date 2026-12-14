# Upspring Advertisers by Domain API: pricing, parameters and code examples

`upspring/advertisers-by-domain` · data API · Upspring · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.1 per call · **Modes:** sync

Use when all you have is a company's website: resolves it to one advertiser and returns the same brief as advertisers/brief, including its spend and traffic scale tiers, their percentile ranks and grades per country.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.1)`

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

The Upspring Advertisers by Domain API resolves a company's web domain into an advertiser brief containing spend, traffic scale tiers, percentile ranks, and market grades. It requires a domain name or URL in the request, with optional parameters to restrict lookups to a specific country or include recent ads. Requests return a status of ready, pending, or unavailable instead of returning a 404 error.

### Use cases

- Look up competitive advertising scale tiers and metrics using only a target company's homepage URL.
- Retrieve an advertiser's newest creative ad assets alongside domain-level performance ratings.
- Evaluate country-specific advertiser grades and ranks by supplying an ISO country code.
- Check whether an advertiser profile exists prior to requesting full analytics via [upspring/advertisers-brief](/apis/upspring/advertisers-brief).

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "domain": "<domain>",
    "status": "unavailable"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data` | The root envelope containing the advertiser brief or resolution status. |
| `data.domain` | The normalized root domain string associated with the lookup request. |
| `data.status` | The processing status of the domain profile, taking the value ready, pending, or unavailable. |

### Notes

- The input `domain` is automatically normalized to the root domain, stripping subdirectories and protocol prefixes.
- Domains not recognized by the system return a status of `unavailable` rather than a 404 HTTP error.
- Setting `sync` to `false` causes immediate returns with a `pending` status and a `refetch_after` polling interval instead of waiting for live resolution.
- Detailed advertiser metrics match the schema provided by [upspring/advertisers-brief](/apis/upspring/advertisers-brief).
- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.1 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/advertisers-by-domain.json`](../../../catalog/models/upspring/advertisers-by-domain.json) · Store page: https://www.sandbase.ai/model/upspring/advertisers-by-domain
