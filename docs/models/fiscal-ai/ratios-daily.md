# Fiscal.ai Ratios Daily API: pricing, parameters and code examples

`fiscal-ai/ratios-daily` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Call when the question is how a ratio moved between reporting dates rather than what it was at them.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/ratios-daily", "ratioId": "<ratioId>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/ratios-daily', {'ratioId': '<ratioId>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/ratios-daily", {
  "ratioId": "<ratioId>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/ratios-daily", sandbase.Params{
	"ratioId": "<ratioId>",
})
```

Same call via the path form: `POST /v1/api/fiscal-ai/ratios-daily` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key. Use when a company has no ticker, or after a rename.  |
| `figi` | string |  | OpenFIGI identifier of the security. Licensed identifier.  |
| `fscl` | string |  | Fiscal.ai's stable company identifier, the `companyFiscalIdentifier` field. The only identifier that survives a ticker change or a relisting, so prefer it when carrying a company between calls.  |
| `isin` | string |  | ISIN of the security. Licensed identifier.  |
| `cusip` | string |  | CUSIP of the security. Licensed identifier.  |
| `ticker` | string |  | Ticker symbol, for example MSFT. Only unique within an exchange, so pass `exchange` with it.  |
| `ratioId` | string | yes | Which ratio to return a daily series for. Only ratios whose `hasDailyData` is true have one.  |
| `currency` | string |  | ISO 4217 code to convert into, for example USD or EUR. Defaults to the company's own reporting currency, and the response carries the rate that was applied.  |
| `exchange` | string |  | Exchange code for `ticker`, for example NASDAQ, or a MIC code for a non-US/CA listing.  |
| `companyKey` | string |  | Exchange and ticker joined by an underscore: `NASDAQ_MSFT` for US and Canadian listings, or MIC code and ticker elsewhere, as in `XWAR_PKN`.  |

## Details

The Fiscal.ai Ratios Daily endpoint returns a day-by-day continuous time series for a financial ratio, recalculated for each trading day using that day's market close and the active fundamentals. Requests require a ratio identifier along with at least one company identifier, such as a Fiscal identifier, company key, ticker, or CIK. An optional ISO currency code can be passed to convert the series into a preferred currency.

### Use cases

- Track how valuation multiples like P/E or EV/EBITDA fluctuate between quarterly earnings reports.
- Backtest algorithmic trading models that depend on daily ratio boundary crossings rather than periodic filing dates.
- Convert continuous daily valuation metrics into an alternate reporting currency for peer group analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/ratios-daily" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ratioId": "<ratioId>"}'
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
| `ratioId` | string | Yes | Which ratio to return a daily series for. Only ratios whose `hasDailyData` is true have one. |
| `currency` | string | No | ISO 4217 code to convert into, for example USD or EUR. Defaults to the company's own reporting currency, and the response carries the rate that was applied. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "fb665c1a335c586aeb85450b05121f73b8278f422129448904bf2b16a7762165",
      "capability": "ratios/daily",
      "error": {
        "code": "missing_option",
        "message": "ratios/daily requires one of fscl or companyKey or ticker or cusip or isin or figi or cik.",
        "status": 400
      },
      "feedbackRef": "afcunXmcqtr",
      "feedbackToken": "v1.WyJmYjY2NWMxYTMzNWM1ODZhZWI4NTQ1MGIwNTEyMWY3M2I4Mjc4ZjQyMjEyOTQ0ODkwNGJmMmIxNmE3NzYyMTY1IiwiZmlzY2FsLWFpIiwicmF0aW9zL2RhaWx5IiwxNzk3MTUwNTcwXQ.bVvuZzLvik-...",
      "provider": "fiscal-ai"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing execution metadata, results, or error objects for the call. |
| `alexandria[].alexandriaId` | Unique hex identifier assigned to the specific query execution. |
| `alexandria[].capability` | The endpoint capability executed, which is ratios/daily. |
| `alexandria[].error.code` | Machine-readable error classification string indicating why the request could not be processed. |
| `alexandria[].error.message` | Human-readable explanation of the error and which parameters are missing or invalid. |
| `alexandria[].error.status` | HTTP status code integer associated with the error response. |
| `alexandria[].feedbackRef` | Alphanumeric reference token used to locate and troubleshoot the execution. |
| `alexandria[].feedbackToken` | Cryptographic token string allowing feedback submission for this specific request. |
| `alexandria[].provider` | The internal provider slug responsible for the dataset. |

### Notes

- Requests must include `ratioId` and at least one company identifier: `fscl`, `companyKey`, `ticker` (with `exchange`), `cusip`, `isin`, `figi`, or `cik`.
- Only ratios where `hasDailyData` is true can be retrieved through this endpoint; verify available metrics via [fiscal-ai/metrics-ratios-list](/apis/fiscal-ai/metrics-ratios-list).
- For standard point-in-time filing period ratios instead of day-by-day recomputed market multiples, use [fiscal-ai/ratios-series](/apis/fiscal-ai/ratios-series).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/ratios-daily.json`](../../../catalog/models/fiscal-ai/ratios-daily.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/ratios-daily
