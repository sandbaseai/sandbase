# Namecheap Search Domains API: pricing, parameters and code examples

`namecheap/search-domains` · data API · Namecheap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Start here with a brand or keyword to see which extensions are free and what Namecheap displays for them.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API checks the availability, aftermarket listing status, and registration pricing for a domain or keyword across multiple top-level domains on Namecheap. It accepts a search term, an optional list of extensions, and flags to retrieve extra aftermarket and pricing data. The response returns domain status, current nameservers, registrar information, and registration costs per extension.

### Use cases

- Check whether a specific brand name is available across common extensions like .com, .net, and .org.
- Identify current registrars, nameservers, and registration years for taken domain names.
- Compare standard, promotional, and renewal rates across multiple TLDs for a target keyword.
- Detect whether an unavailable domain has an active listing on the Namecheap aftermarket.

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

### Response fields

| Field | Meaning |
|---|---|
| `available_count` | The total number of searched extensions that are currently open for registration. |
| `candidate_tlds[]` | List of top-level domain extensions evaluated during the search query. |
| `results[].domain` | The fully qualified domain name evaluated in this result item. |
| `results[].available` | A boolean indicating whether the domain is available for immediate registration. |
| `results[].created_year` | The four-digit calendar year the domain was first registered, or null if unregistered. |
| `results[].registrar` | The name of the current domain registrar if the domain is registered. |
| `results[].nameservers[]` | Hostnames of the active authoritative DNS nameservers for the domain. |
| `results[].pricing.register_price` | The promotional or initial registration fee for the specified duration, in the listed currency. |
| `results[].aftermarket.status` | The listing status of the domain in Namecheap's aftermarket, such as 'notfound'. |

### Notes

- The query parameter accepts a standalone keyword, a full domain including an extension, or a pasted Namecheap search results URL.
- Supplying custom extensions via the tlds parameter accepts up to 28 items without leading dots; if omitted, it defaults to a standard list of 20 popular TLDs.
- Setting include_aftermarket or include_pricing to true triggers additional lookups to populate the respective child objects.
- To look up raw catalog fees across all extensions independently of a keyword search, refer to [namecheap/tld-pricing](/apis/namecheap/tld-pricing).
- Data comes from Namecheap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/namecheap/search-domains.json`](../../../catalog/models/namecheap/search-domains.json) · Store page: https://www.sandbase.ai/model/namecheap/search-domains
