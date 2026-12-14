# ECB Fx Rates API: pricing, parameters and code examples

`ecb/fx-rates` · data API · European Central Bank · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Official ECB EUR exchange rates (e.g.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ecb/fx-rates"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ecb/fx-rates', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ecb/fx-rates", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ecb/fx-rates", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/ecb/fx-rates` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `base` | string |  | With quote: also derive the cross rate quote-per-base (e.g. base USD, quote JPY gives JPY per 1 USD) from the two EUR legs on each common date. Non-EUR. Pattern: ^[A-Za-z]{3}$.  |
| `date` | string |  | One day, YYYY-MM-DD. Weekends and TARGET holidays have no rates (not_found). Mutually exclusive with start_date/end_date. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `quote` | string |  | With base: the currency the cross rate is expressed in. Non-EUR, different from base. Pattern: ^[A-Za-z]{3}$.  |
| `end_date` | string |  | Last day of a range, YYYY-MM-DD (inclusive). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `currencies` | array |  | ISO 4217 codes of the currencies to quote against the euro, e.g. ["USD", "JPY", "GBP"]. Case-insensitive. EUR itself is not a series (every rate is per 1 EUR). Optional when base/quote is given.  |
| `start_date` | string |  | First day of a range, YYYY-MM-DD (inclusive). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |

## Details

Euro foreign exchange reference rates from the ECB (EXR dataflow, series D.{CUR}.EUR.SP00.A): units of each currency per 1 EUR for the latest business day (default), one date or a date range, each row with its actual observation date. Optionally derives a cross rate between two non-euro currencies (base/quote) from the EUR legs on the same date, flagged derived:true with its formula. ECB rates are published around 16:00 CET on TARGET business days, so 'latest' is often the previous business day.

### When to use

Official ECB EUR exchange rates (e.g. EUR/USD reference rate on a date, latest EUR/JPY, a month of EUR/GBP), or a cross rate such as USD/JPY computed from ECB reference rates.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ecb/fx-rates" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `base` | string | No | With quote: also derive the cross rate quote-per-base (e.g. base USD, quote JPY gives JPY per 1 USD) from the two EUR legs on each common date. Non-EUR. Pattern: ^[A-Za-z]{3}$. |
| `currencies` | array<string> | No | ISO 4217 codes of the currencies to quote against the euro, e.g. ["USD", "JPY", "GBP"]. Case-insensitive. EUR itself is not a series (every rate is per 1 EUR). Optional when base/quote is given. |
| `date` | string | No | One day, YYYY-MM-DD. Weekends and TARGET holidays have no rates (not_found). Mutually exclusive with start_date/end_date. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `end_date` | string | No | Last day of a range, YYYY-MM-DD (inclusive). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `quote` | string | No | With base: the currency the cross rate is expressed in. Non-EUR, different from base. Pattern: ^[A-Za-z]{3}$. |
| `start_date` | string | No | First day of a range, YYYY-MM-DD (inclusive). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": "Source: European Central Bank (ECB Data Portal)",
  "cross_rates": [],
  "end_date": null,
  "missing_currencies": [],
  "mode": "latest",
  "modifications": null,
  "observed_at_ms": 1791674450661,
  "publication_note": "ECB euro foreign exchange reference rates are units of currency per 1 EUR, set at the 14:15 CET concertation and published around 16:00 CET on TARGET busines...",
  "rates": [
    {
      "currency": "USD",
      "currency_name": "US dollar",
      "date": "2026-10-09",
      "obs_status": "A",
      "rate": 1.1206,
      "series_key": "D.USD.EUR.SP00.A"
    }
  ],
  "source_url": "https://data-api.ecb.europa.eu/service/data/EXR/D.USD+JPY.EUR.SP00.A?format=jsondata&lastNObservations=1",
  "start_date": null,
  "terms_url": "https://www.ecb.europa.eu/services/disclaimer/html/index.en.html"
}
```

### Notes

- Data comes from ECB and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ecb/fx-rates.json`](../../../catalog/models/ecb/fx-rates.json) · Store page: https://www.sandbase.ai/model/ecb/fx-rates
