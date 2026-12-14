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
  -d '{"model": "namecheap/check-domains", "domains": ["[]"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('namecheap/check-domains', {'domains': ['[]']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("namecheap/check-domains", {
  "domains": [
    "[]"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "namecheap/check-domains", sandbase.Params{
	"domains": []any{"[]"},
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

Check availability of up to 28 exact domain names (sld.tld) through the availability service behind namecheap.com's domain search, with premium fees, registrar/WHOIS hints, aftermarket listing status and Namecheap's displayed standard TLD pricing. Unknown and unavailable are reported separately; prices are observed quotes in USD.

### When to use

You already know the exact names to check. For a keyword plus a set of extensions use search_domains.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/namecheap/check-domains" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"domains": ["[]"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `domains` | array<string> | Yes | Exact domain names, ASCII, e.g. "coffee.shop". Duplicates are removed; names are lowercased. |
| `include_aftermarket` | boolean | No | Also query the Namecheap aftermarket listing status for each name (one extra request). |
| `include_pricing` | boolean | No | Also attach Namecheap's displayed standard register/renew/transfer pricing per TLD (one extra request). |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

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
      "extensions_taken": 467,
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
        "register_hint": "47% off 1st year",
        "register_price": 34.98,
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
  "observed_at_ms": 1790976255833
}
```

### Notes

- Data comes from Namecheap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/namecheap/check-domains.json`](../../../catalog/models/namecheap/check-domains.json) · Store page: https://www.sandbase.ai/model/namecheap/check-domains
