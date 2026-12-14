# XE Currency Profile API: pricing, parameters and code examples

`xe/currency-profile` · data API · XE · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Reference facts about a currency.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xe/currency-profile", "currency": "JPY"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xe/currency-profile', {'currency': 'JPY'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("xe/currency-profile", {
  "currency": "JPY"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "xe/currency-profile", sandbase.Params{
	"currency": "JPY",
})
```

Same call via the path form: `POST /v1/api/xe/currency-profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `currency` | string | yes | Currency code (EUR) or encyclopedia slug (eur-euro) as in list_currencies or historical_table rows.  |

## Details

XE's currency encyclopedia entry for one currency: code, slug, name and plural, issuing country and the countries that use it, symbol and minor unit, coins and banknotes in circulation, central bank (name, URL, policy rate), inflation rate, nicknames, XE's top conversion, tradability, the encyclopedia text as HTML, and the popular live rates XE shows on the page. `currency` is a code (EUR) or the page slug (eur-euro).

### When to use

Reference facts about a currency. For rates use convert, live_rates or historical_table.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xe/currency-profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"currency": "JPY"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `currency` | string | Yes | Currency code (EUR) or encyclopedia slug (eur-euro) as in list_currencies or historical_table rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "banknotes": [
    {
      "frequency": "freq",
      "unit": "major",
      "value": "1000"
    }
  ],
  "central_bank": {
    "name": "Bank of Japan",
    "url": "https://www.boj.or.jp"
  },
  "central_bank_rate": 0.0125,
  "code": "JPY",
  "coins": [
    {
      "frequency": "freq",
      "unit": "major",
      "value": "1"
    }
  ],
  "country": "Japan",
  "description_html": "<p><strong>Importance of the Japanese Yen</strong>\r\n<br />\r\nThe Japanese Yen is the third most traded currency in the world, and the most heavily traded curr...",
  "inflation_rate": 0.005,
  "is_crypto": false,
  "is_tradable": true,
  "minor_unit": {
    "label": "1/100 = Sen",
    "symbol": "sen",
    "symbol_on_right": true
  },
  "name": "Japanese Yen",
  "nicknames": [],
  "observed_at_ms": 1797197075766,
  "plural_name": "Yen",
  "popular_rates": [
    {
      "from": "EUR",
      "percentage_change": -0.00045864878289106185,
      "rate": 1.0782767342714366,
      "rate_change": -0.0004947772407726259,
      "to": "USD",
      "trend": "down"
    }
  ],
  "slug": "jpy-japanese-yen",
  "source_url": "https://www.xe.com/en-us/currency/jpy-japanese-yen/",
  "symbol": "¥",
  "symbol_on_right": false,
  "top_conversion": {
    "from": "JPY",
    "to": "USD"
  },
  "users": [
    "Japan"
  ]
}
```

### Notes

- Data comes from XE Currency and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xe/currency-profile.json`](../../../catalog/models/xe/currency-profile.json) · Store page: https://www.sandbase.ai/model/xe/currency-profile
