# Namecheap Tld Pricing API: pricing, parameters and code examples

`namecheap/tld-pricing` · data API · Namecheap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Compare extension prices or look up renewal/transfer cost for a TLD.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "namecheap/tld-pricing"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('namecheap/tld-pricing', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("namecheap/tld-pricing", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "namecheap/tld-pricing", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/namecheap/tld-pricing` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tlds` | array |  | TLDs without the leading dot, e.g. ["com","io"]. Omit for the full catalog (paged with offset/limit).  |
| `limit` | number |  | Catalog page size (full-catalog mode).  |
| `offset` | number |  | Catalog paging offset (full-catalog mode).  |
| `duration_years` | number |  | Registration term the gateway should price.  |

## Details

This API retrieves registration, renewal, and transfer pricing in USD for top-level domains (TLDs) listed on Namecheap. It accepts an optional list of specific TLD extensions or pagination parameters to browse the full pricing catalog, along with an optional registration term duration in years.

### Use cases

- Look up the current renewal or transfer cost for a specific domain extension.
- Compare registration fees across the full catalog of supported TLDs.
- Check feature compatibility like DNSSEC and IDN support for target extensions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/namecheap/tld-pricing" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `duration_years` | number | No | Registration term the gateway should price. |
| `limit` | number | No | Catalog page size (full-catalog mode). |
| `offset` | number | No | Catalog paging offset (full-catalog mode). |
| `tlds` | array<string> | No | TLDs without the leading dot, e.g. ["com","io"]. Omit for the full catalog (paged with offset/limit). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 100,
  "currency": "USD",
  "duration_years": 1,
  "missing_tlds": [],
  "next_offset": 100,
  "observed_at_ms": 1797167843813,
  "source_url": "https://www.namecheap.com/api/v1/ncpl/landingpages/gateway/getdomainspricingdetails",
  "tlds": [
    {
      "country": null,
      "currency": "USD",
      "dnssec_supported": true,
      "duration_years": 1,
      "has_additional_cost": false,
      "idn_supported": true,
      "needs_extended_attributes": false,
      "register": null,
      "registrar_lock_supported": true,
      "renew": {
        "hint": null,
        "mode": 0,
        "price": 22.98,
        "regular_price": 22.98
      },
      "tld": "0z",
      "tld_type": "Handshake",
      "transfer": null
    }
  ],
  "total_count": 1116
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of TLD pricing objects returned in the current response page. |
| `total_count` | The total number of TLDs available in the entire catalog matching the request. |
| `next_offset` | The offset value to pass in the next request to fetch the subsequent page of results. |
| `tlds[].tld` | The domain extension string without any leading dot. |
| `tlds[].tld_type` | The classification category of the extension, such as 'Handshake'. |
| `tlds[].dnssec_supported` | Boolean indicating whether the registry supports Domain Name System Security Extensions (DNSSEC). |
| `tlds[].renew.price` | The active renewal cost for the specified duration in USD. |
| `tlds[].renew.regular_price` | The standard non-promotional renewal cost in USD. |
| `tlds[].duration_years` | The pricing duration in years evaluated for the extension. |

### Notes

- When querying specific extensions via 'tlds', supply names without leading dots (such as 'com' instead of '.com').
- Omit the 'tlds' array to paginate through the full catalog using 'limit' and 'offset', and track progress using 'next_offset' and 'total_count'.
- Domain action fields like 'register' or 'transfer' can return null if that action is not supported or currently offered for the extension.
- To verify domain availability alongside extension pricing, consult the [namecheap/check-domains](/apis/namecheap/check-domains) API.
- Data comes from Namecheap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/namecheap/tld-pricing.json`](../../../catalog/models/namecheap/tld-pricing.json) · Store page: https://www.sandbase.ai/model/namecheap/tld-pricing
