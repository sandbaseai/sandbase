# Namecheap Check Domains API: pricing, parameters and code examples

`namecheap/check-domains` · data API · Namecheap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You already know the exact names to check.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "namecheap/check-domains", "domains": ["coffee.io", "coffee.shop"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('namecheap/check-domains', {'domains': ['coffee.io', 'coffee.shop']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("namecheap/check-domains", {
  "domains": [
    "coffee.io",
    "coffee.shop"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "namecheap/check-domains", sandbase.Params{
	"domains": []any{"coffee.io", "coffee.shop"},
})
```

Same call via the path form: `POST /v1/api/namecheap/check-domains` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `domains` | array | yes | Exact domain names, ASCII, e.g. "coffee.shop". Duplicates are removed; names are lowercased.  |
| `include_pricing` | boolean |  | Also attach Namecheap's displayed standard register/renew/transfer pricing per TLD (one extra request).  |
| `include_aftermarket` | boolean |  | Also query the Namecheap aftermarket listing status for each name (one extra request).  |

## Details

This API checks registration availability and pricing details for up to 28 exact domain names. It takes an array of fully qualified domain strings with optional flags to retrieve aftermarket listings and standard TLD fee schedules. The response reports availability status, registration reasons, registrar and nameserver metadata, and observed quotes in USD.

### Use cases

- Verify the availability of a specific brand name across multiple TLD extensions simultaneously.
- Check if an unavailable domain is listed for sale on the aftermarket along with its buyout price.
- Retrieve first-year registration, annual renewal, and transfer fees for target domain extensions.
- Inspect the registrar and nameserver hints for registered or reserved domain names.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/namecheap/check-domains" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"domains": ["coffee.io", "coffee.shop"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `domains` | array<string> | Yes | Exact domain names, ASCII, e.g. "coffee.shop". Duplicates are removed; names are lowercased. |
| `include_aftermarket` | boolean | No | Also query the Namecheap aftermarket listing status for each name (one extra request). |
| `include_pricing` | boolean | No | Also attach Namecheap's displayed standard register/renew/transfer pricing per TLD (one extra request). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 2,
  "domains": [
    {
      "aftermarket": {
        "fast_transfer": false,
        "listing_type": "buynow",
        "price": 225000,
        "retail_price": 225000,
        "status": "active"
      },
      "available": false,
      "created_year": 2012,
      "domain": "coffee.io",
      "error": null,
      "extensions_taken": 474,
      "last_sale": null,
      "lookup_type": "EPP",
      "nameservers": [
        "ns1.atom.com"
      ],
      "premium": false,
      "premium_fee": null,
      "premium_renewal_fee": null,
      "pricing": {
        "currency": "USD",
        "duration_years": 1,
        "register_hint": "55% off 1st year",
        "register_price": 29.98,
        "register_regular_price": 65.98,
        "renewal_price": 75.98,
        "renewal_regular_price": 75.98,
        "tld": "io",
        "tld_type": "CCTLD",
        "transfer_price": 65.98,
        "transfer_regular_price": 65.98
      },
      "reason": "Domain exists",
      "registrar": "GoDaddy.com, LLC",
      "source_url": "https://www.namecheap.com/domains/registration/results/?domain=coffee.io",
      "status": "unavailable"
    }
  ],
  "observed_at_ms": 1797262479022
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of domain results returned in the response. |
| `domains[].domain` | The exact domain name evaluated in lowercase ASCII format. |
| `domains[].available` | Boolean indicator showing true if the domain is open for immediate registration, otherwise false. |
| `domains[].status` | Overall availability classification string, such as "available" or "unavailable". |
| `domains[].reason` | The underlying condition for the status, such as "Domain exists" or "reserved". |
| `domains[].aftermarket.price` | The aftermarket purchase price quoted in USD, or null if unlisted. |
| `domains[].pricing.register_price` | Promotional or standard first-year registration fee in USD for the domain's TLD. |
| `domains[].pricing.renewal_price` | Standard annual renewal fee in USD for the domain's TLD. |
| `domains[].nameservers[]` | Hostnames of the nameservers configured for the registered domain. |

### Notes

- The domains array accepts a maximum of 28 exact names per request; inputs are deduplicated and lowercased automatically.
- Setting include_aftermarket or include_pricing to true performs additional lookups to populate secondary market values and regular TLD registration tiers.
- To generate variations from a single keyword across multiple extensions instead of querying exact names, use [namecheap/search-domains](/apis/namecheap/search-domains).
- Data comes from Namecheap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/namecheap/check-domains.json`](../../../catalog/models/namecheap/check-domains.json) · Store page: https://www.sandbase.ai/model/namecheap/check-domains
