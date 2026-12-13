# UN Comtrade Reference Codes API: pricing, parameters and code examples

`un-comtrade/reference-codes` · data API · UN Comtrade · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Resolve a country or product name to the numeric/HS code the other functions need (China -> 156, 'static converters' -> 850440), or list the valid flow, customs or transport codes.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "un-comtrade/reference-codes", "table": "Reporters"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('un-comtrade/reference-codes', {'table': 'Reporters'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("un-comtrade/reference-codes", {
  "table": "Reporters"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "un-comtrade/reference-codes", sandbase.Params{
	"table": "Reporters",
})
```

Same call via the path form: `POST /v1/api/un-comtrade/reference-codes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum rows returned after filtering (HS has 8262 rows).  |
| `query` | string |  | Keep rows whose id or text contains this (case-insensitive).  |
| `table` | string | yes | Table name as listed above (case-sensitive, as the file is named). Pattern: ^[A-Za-z0-9]{1,32}$.  |

## Details

A UN Comtrade reference code table (GET /files/v1/app/reference/{table}.json): Reporters, partnerAreas, HS (all editions combined), H0-H6, S1-S4, SS, B4, B5, EB, EB02, EB10, EB10S, tradeRegimes (flows), ModeOfTransportCodes, CustomsCodes, QuantityUnits, ModeOfSupply, Frequency, TradeDataItems. Optional case-insensitive substring filter on code and text; rows pass through with the table's own columns. An unknown table name is not_found.

### When to use

Resolve a country or product name to the numeric/HS code the other functions need (China -> 156, 'static converters' -> 850440), or list the valid flow, customs or transport codes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/un-comtrade/reference-codes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"table": "Reporters"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Maximum rows returned after filtering (HS has 8262 rows). |
| `query` | string | No | Keep rows whose id or text contains this (case-insensitive). |
| `table` | string | Yes | Table name as listed above (case-sensitive, as the file is named). Pattern: ^[A-Za-z0-9]{1,32}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "codes": [
    {
      "entryEffectiveDate": "1900-01-01T00:00:00",
      "id": "4",
      "isGroup": false,
      "reporterCode": 4,
      "reporterCodeIsoAlpha2": "AF",
      "reporterCodeIsoAlpha3": "AFG",
      "reporterDesc": "Afghanistan",
      "reporterNote": "Afghanistan",
      "text": "Afghanistan"
    }
  ],
  "count": 200,
  "matched": 256,
  "observed_at_ms": 1797167779147,
  "query": null,
  "source_url": "https://comtradeapi.un.org/files/v1/app/reference/Reporters.json",
  "table": "Reporters",
  "total": 256
}
```

### Notes

- Data comes from UN Comtrade through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/un-comtrade/reference-codes.json`](../../../catalog/models/un-comtrade/reference-codes.json) · Store page: https://www.sandbase.ai/model/un-comtrade/reference-codes
