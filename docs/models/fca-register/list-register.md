# FCA Register List Register API: pricing, parameters and code examples

`fca-register/list-register` · data API · FCA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

You need the complete list of registered cryptoasset firms or of unregistered cryptoasset businesses the FCA warns about.

## Pricing

- **$0.01 per call** (USD)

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 13,
  "next_page": null,
  "observed_at_ms": 1791167132568,
  "page": 1,
  "page_size": 20,
  "register": "cryptoasset_unregistered",
  "results": [
    {
      "country": null,
      "emoney_status": "Unauthorised",
      "firm_id": "0010X00004ETlmgQAD",
      "frn": null,
      "mld_status": null,
      "mld_status_effective_date": null,
      "name": "Bitcoin Loophole/ Bitcoin News Trader",
      "postcode": null,
      "source_url": "https://register.fca.org.uk/s/firm?id=0010X00004ETlmgQAD",
      "status": null,
      "unregistered_from": "2023-03-30",
      "websites": [
        "http://bitcoinloophole.com or bitcoinloophole.io"
      ]
    }
  ],
  "total": 13
}
```

### Notes

- Data comes from FCA Register and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fca-register/list-register.json`](../../../catalog/models/fca-register/list-register.json) · Store page: https://www.sandbase.ai/model/fca-register/list-register
