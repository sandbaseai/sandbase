# Namecheap Search Domains API: pricing, parameters and code examples

`namecheap/search-domains` · data API · Namecheap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Start here with a brand or keyword to see which extensions are free and what Namecheap displays for them.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "namecheap/search-domains", "query": "ammo"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('namecheap/search-domains', {'query': 'ammo'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("namecheap/search-domains", {
  "query": "ammo"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "namecheap/search-domains", sandbase.Params{
	"query": "ammo",
})
```

Same call via the path form: `POST /v1/api/namecheap/search-domains` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tlds` | array |  | Extensions to try (without the leading dot). Defaults to a fixed set of 20 popular extensions.  |
| `query` | string | yes | Keyword ("coffee"), a full domain ("coffee.shop") or a pasted namecheap.com results URL with ?domain=.  |
| `include_pricing` | boolean |  | Also attach Namecheap's displayed standard register/renew/transfer pricing per TLD (one extra request).  |
| `include_aftermarket` | boolean |  | Also query the Namecheap aftermarket listing status for each name (one extra request).  |

## Details

Search a keyword or domain across Namecheap-supported extensions: the exact name (when a TLD is given) plus a default or caller-supplied set of up to 28 TLDs, each resolved through the availability service with premium fees, aftermarket status and Namecheap's displayed pricing.

### When to use

Start here with a brand or keyword to see which extensions are free and what Namecheap displays for them.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/namecheap/search-domains" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "ammo"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `include_aftermarket` | boolean | No | Also query the Namecheap aftermarket listing status for each name (one extra request). |
| `include_pricing` | boolean | No | Also attach Namecheap's displayed standard register/renew/transfer pricing per TLD (one extra request). |
| `query` | string | Yes | Keyword ("coffee"), a full domain ("coffee.shop") or a pasted namecheap.com results URL with ?domain=. |
| `tlds` | array<string> | No | Extensions to try (without the leading dot). Defaults to a fixed set of 20 popular extensions. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "available_count": 3,
  "candidate_tlds": [
    "com"
  ],
  "count": 20,
  "observed_at_ms": 1797167842691,
  "query": "ammo",
  "results": [
    {
      "aftermarket": {
        "fast_transfer": null,
        "listing_type": null,
        "price": null,
        "retail_price": null,
        "status": "notfound"
      },
      "available": false,
      "created_year": 1997,
      "domain": "ammo.com",
      "error": null,
      "extensions_taken": 192,
      "last_sale": null,
      "lookup_type": "EPP",
      "nameservers": [
        "mckenzie.ns.cloudflare.com"
      ],
      "premium": false,
      "premium_fee": null,
      "premium_renewal_fee": null,
      "pricing": {
        "currency": "USD",
        "duration_years": 1,
        "register_hint": "24% off 1st year",
        "register_price": 12.08,
        "register_regular_price": 15.98,
        "renewal_price": 19.98,
        "renewal_regular_price": 19.98,
        "tld": "com",
        "tld_type": "GTLD",
        "transfer_price": 12.28,
        "transfer_regular_price": 15.98
      },
      "reason": "Domain exists",
      "registrar": "DomainSpot LLC",
      "source_url": "https://www.namecheap.com/domains/registration/results/?domain=ammo.com",
      "status": "unavailable"
    }
  ],
  "sld": "ammo",
  "tld": null
}
```

### Notes

- Data comes from Namecheap through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/namecheap/search-domains.json`](../../../catalog/models/namecheap/search-domains.json) · Store page: https://www.sandbase.ai/model/namecheap/search-domains
