# FCA Register List Register API: pricing, parameters and code examples

`fca-register/list-register` · data API · FCA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You need the complete list of registered cryptoasset firms or of unregistered cryptoasset businesses the FCA warns about.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fca-register/list-register", "register": "cryptoasset_registered"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fca-register/list-register', {'register': 'cryptoasset_registered'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fca-register/list-register", {
  "register": "cryptoasset_registered"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fca-register/list-register", sandbase.Params{
	"register": "cryptoasset_registered",
})
```

Same call via the path form: `POST /v1/api/fca-register/list-register` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page of the client-side slice  |
| `register` | string | yes | `cryptoasset_registered` (CA) or `cryptoasset_unregistered` (U)  |
| `page_size` | number |  | Rows per page (default 20)  |

## Details

List one of the register's pre-set lists: firms registered under the Money Laundering Regulations for cryptoasset activities (getCAResults, /s/search?predefined=CA) or the FCA's list of unregistered cryptoasset businesses (getUResults, /s/search?predefined=U). The register returns the whole list; `page`/`page_size` slice it (default 20 rows).

### When to use

You need the complete list of registered cryptoasset firms or of unregistered cryptoasset businesses the FCA warns about.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fca-register/list-register" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"register": "cryptoasset_registered"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | 1-based page of the client-side slice |
| `page_size` | number | No | Rows per page (default 20) |
| `register` | string | Yes | `cryptoasset_registered` (CA) or `cryptoasset_unregistered` (U) |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 20,
  "next_page": 2,
  "observed_at_ms": 1797196986634,
  "page": 1,
  "page_size": 20,
  "register": "cryptoasset_registered",
  "results": [
    {
      "country": "UNITED KINGDOM",
      "emoney_status": "Authorised",
      "firm_id": "0010X00004H8km8QAB",
      "frn": "823590",
      "mld_status": "MLRs Registered",
      "mld_status_effective_date": "2026-07-31",
      "name": "Robinhood U.K. Ltd",
      "postcode": "EC3A 8BE",
      "source_url": "https://register.fca.org.uk/s/firm?id=0010X00004H8km8QAB",
      "status": "Authorised",
      "unregistered_from": null,
      "websites": []
    }
  ],
  "total": 75
}
```

### Notes

- Data comes from FCA Register and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fca-register/list-register.json`](../../../catalog/models/fca-register/list-register.json) · Store page: https://www.sandbase.ai/model/fca-register/list-register
