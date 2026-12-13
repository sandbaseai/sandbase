# Fiscal.ai Prices Intraday API: pricing, parameters and code examples

`fiscal-ai/prices-intraday` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Call when the question is about movement within a session - a reaction to an announcement, say.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/prices-intraday"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/prices-intraday', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/prices-intraday", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/prices-intraday", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/prices-intraday` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key. Use when a company has no ticker, or after a rename.  |
| `figi` | string |  | OpenFIGI identifier of the security. Licensed identifier.  |
| `fscl` | string |  | Fiscal.ai's stable company identifier, the `companyFiscalIdentifier` field. The only identifier that survives a ticker change or a relisting, so prefer it when carrying a company between calls.  |
| `isin` | string |  | ISIN of the security. Licensed identifier.  |
| `cusip` | string |  | CUSIP of the security. Licensed identifier.  |
| `ticker` | string |  | Ticker symbol, for example MSFT. Only unique within an exchange, so pass `exchange` with it.  |
| `endDate` | string |  | Inclusive end date, ISO 8601.  |
| `exchange` | string |  | Exchange code for `ticker`, for example NASDAQ, or a MIC code for a non-US/CA listing.  |
| `startDate` | string |  | Inclusive start date, ISO 8601.  |
| `companyKey` | string |  | Exchange and ticker joined by an underscore: `NASDAQ_MSFT` for US and Canadian listings, or MIC code and ticker elsewhere, as in `XWAR_PKN`.  |

## Details

Intraday prices, one entry per trade.

### When to use

Call when the question is about movement within a session - a reaction to an announcement, say. Rounded to two decimals, so it is not a tick feed for execution purposes. Fiscal.ai documents no exchange or date-range coverage for this series: a listing or window it holds no trades for answers an empty array, not an error, and that can be a coverage gap as much as a day without a session. Call prices/daily for the same listing and dates to tell the two apart, and fall back to it for a non-US listing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/prices-intraday" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `fscl` | string | No | Fiscal.ai's stable company identifier, the `companyFiscalIdentifier` field. The only identifier that survives a ticker change or a relisting, so prefer it when carrying a company between calls. |
| `companyKey` | string | No | Exchange and ticker joined by an underscore: `NASDAQ_MSFT` for US and Canadian listings, or MIC code and ticker elsewhere, as in `XWAR_PKN`. |
| `ticker` | string | No | Ticker symbol, for example MSFT. Only unique within an exchange, so pass `exchange` with it. |
| `exchange` | string | No | Exchange code for `ticker`, for example NASDAQ, or a MIC code for a non-US/CA listing. |
| `cusip` | string | No | CUSIP of the security. Licensed identifier. |
| `isin` | string | No | ISIN of the security. Licensed identifier. |
| `figi` | string | No | OpenFIGI identifier of the security. Licensed identifier. |
| `cik` | string | No | SEC Central Index Key. Use when a company has no ticker, or after a rename. |
| `startDate` | string | No | Inclusive start date, ISO 8601. |
| `endDate` | string | No | Inclusive end date, ISO 8601. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "4f736e8145b88e9dc4da7c55b80ef01e01d39726c8783f8ae6c9c1da2590edb7",
      "capability": "prices/intraday",
      "error": {
        "code": "missing_option",
        "message": "prices/intraday requires one of fscl or companyKey or ticker or cusip or isin or figi or cik.",
        "status": 400
      },
      "feedbackRef": "aFWIwQQ-TQs",
      "feedbackToken": "v1.WyI0ZjczNmU4MTQ1Yjg4ZTlkYzRkYTdjNTViODBlZjAxZTAxZDM5NzI2Yzg3ODNmOGFlNmM5YzFkYTI1OTBlZGI3IiwiZmlzY2FsLWFpIiwicHJpY2VzL2ludHJhZGF5IiwxNzk3MTUwNTc1XQ.qLSScTl...",
      "provider": "fiscal-ai"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Fiscal.ai through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/prices-intraday.json`](../../../catalog/models/fiscal-ai/prices-intraday.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/prices-intraday
