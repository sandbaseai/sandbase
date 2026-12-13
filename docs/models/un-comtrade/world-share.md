# UN Comtrade World Share API: pricing, parameters and code examples

`un-comtrade/world-share` · data API · UN Comtrade · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

How large a reporter is in world goods or services trade in a year or month, and whether its figures for that period are published or estimated.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "un-comtrade/world-share", "period": "2012", "reporter_code": "156"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('un-comtrade/world-share', {'period': '2012', 'reporter_code': '156'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("un-comtrade/world-share", {
  "period": "2012",
  "reporter_code": "156"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "un-comtrade/world-share", sandbase.Params{
	"period": "2012",
	"reporter_code": "156",
})
```

Same call via the path form: `POST /v1/api/un-comtrade/world-share` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `period` | string | yes | Period(s) YYYY or YYYYMM, comma-separated, or `recent`. Pattern: ^(recent\|\d{4}(\d{2})?(,\d{4}(\d{2})?)*)$.  |
| `freq_code` | string |  | Frequency: A annual (period YYYY), M monthly (period YYYYMM).  |
| `type_code` | string |  | Type of trade: C commodities (goods), S services.  |
| `reporter_code` | string | yes | UN M49 numeric reporter code(s), comma-separated (156 China, 842 USA, 276 Germany). Look codes up with reference_codes table=Reporters. Pattern: ^\d{1,4}(,\d{1,4})*$.  |

## Details

A reporter's share of world trade for a period, including UN estimates where the reporter has not published (GET /public/v1/getWorldShare/{type}/{freq}), with availability and release dates.

### When to use

How large a reporter is in world goods or services trade in a year or month, and whether its figures for that period are published or estimated.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/un-comtrade/world-share" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"period": "2012", "reporter_code": "156"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `freq_code` | string | No | Frequency: A annual (period YYYY), M monthly (period YYYYMM). |
| `period` | string | Yes | Period(s) YYYY or YYYYMM, comma-separated, or `recent`. Pattern: ^(recent/\d{4}(\d{2})?(,\d{4}(\d{2})?)*)$. |
| `reporter_code` | string | Yes | UN M49 numeric reporter code(s), comma-separated (156 China, 842 USA, 276 Germany). Look codes up with reference_codes table=Reporters. Pattern: ^\d{1,4}(,\d{1,4})*$. |
| `type_code` | string | No | Type of trade: C commodities (goods), S services. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 1,
  "observed_at_ms": 1797167781914,
  "request": {
    "freq_code": "A",
    "period": "2012",
    "reporter_code": "156",
    "type_code": "C"
  },
  "shares": [
    {
      "data_count": 1,
      "dataset_desc": "China CA 2012",
      "first_released": "2013-05-22T23:19:21.98",
      "freq_code": "A",
      "is_available": true,
      "last_released": "2013-05-22T23:19:21.98",
      "period": "2012",
      "reporter_code": 156,
      "reporter_desc": "China",
      "reporter_iso": "CHN",
      "type_code": "C",
      "world_share": 0.10478197724495496
    }
  ],
  "source_url": "https://comtradeapi.un.org/public/v1/getWorldShare/C/A?period=2012&reporterCode=156"
}
```

### Notes

- Data comes from UN Comtrade through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/un-comtrade/world-share.json`](../../../catalog/models/un-comtrade/world-share.json) · Store page: https://www.sandbase.ai/model/un-comtrade/world-share
