# EODHD Exchanges List API: pricing, parameters and code examples

`eodhd/exchanges-list` · data API · EODHD · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.2 per call · **Modes:** sync

List the exchanges EODHD covers, about 70, with the exchange code used as the ticker suffix, operating MICs, country, and currency.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.2)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eodhd/exchanges-list"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eodhd/exchanges-list', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eodhd/exchanges-list", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eodhd/exchanges-list", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/eodhd/exchanges-list` with the body above minus `model`.

## Details

Returns a comprehensive list of all supported global exchanges and asset categories along with their identifiers. Each entry includes the exchange ticker suffix, full name, country codes, operating MICs, and native trading currency. The endpoint requires no input parameters.

### Use cases

- Look up exchange suffix codes required for requesting ticker-specific market data.
- Map international Market Identifier Codes (MIC) to platform-specific exchange codes.
- Identify default trading currencies and country codes across international equity markets.
- Populate market and exchange selection menus in financial dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eodhd/exchanges-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "Code": "US",
    "Country": "USA",
    "CountryISO2": "US",
    "CountryISO3": "USA",
    "Currency": "USD",
    "Name": "USA Stocks",
    "OperatingMIC": "XNAS, XNYS, OTCM, XCBO"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[].Code` | The exchange identifier string used as a suffix in ticker queries (e.g., 'US', 'LSE'). |
| `[].Country` | The common name of the country where the exchange is located, or 'Unknown' for virtual categories. |
| `[].CountryISO2` | The two-letter ISO 3166-1 alpha-2 country code. |
| `[].CountryISO3` | The three-letter ISO 3166-1 alpha-3 country code. |
| `[].Currency` | The primary ISO 4217 three-letter currency code used for trading on the exchange. |
| `[].Name` | The full descriptive name of the exchange or market. |
| `[].OperatingMIC` | One or more comma-separated ISO 10383 Market Identifier Codes corresponding to the exchange. |

### Notes

- Virtual market categories like CC (crypto), FOREX, MONEY, GBOND, and EUFUND have empty or 'Unknown' country fields.
- This endpoint does not paginate and returns all supported exchanges in a single array.
- To retrieve all securities listed on an individual exchange, pass the exchange's Code to [eodhd/exchanges-symbols](/apis/eodhd/exchanges-symbols).
- Data comes from EODHD and is returned as the source publishes it.

### Pricing

$0.2 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eodhd/exchanges-list.json`](../../../catalog/models/eodhd/exchanges-list.json) · Store page: https://www.sandbase.ai/model/eodhd/exchanges-list
