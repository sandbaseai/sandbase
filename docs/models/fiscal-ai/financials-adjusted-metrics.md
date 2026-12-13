# Fiscal.ai Financials Adjusted Metrics API: pricing, parameters and code examples

`fiscal-ai/financials-adjusted-metrics` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.06 per call · **Modes:** sync

Call when comparing against analyst estimates or consensus, which are quoted on an adjusted basis rather than a GAAP one.

## Pricing

- **$0.06 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/financials-adjusted-metrics"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/financials-adjusted-metrics', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/financials-adjusted-metrics", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/financials-adjusted-metrics", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/financials-adjusted-metrics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key. Use when a company has no ticker, or after a rename.  |
| `figi` | string |  | OpenFIGI identifier of the security. Licensed identifier.  |
| `fscl` | string |  | Fiscal.ai's stable company identifier, the `companyFiscalIdentifier` field. The only identifier that survives a ticker change or a relisting, so prefer it when carrying a company between calls.  |
| `isin` | string |  | ISIN of the security. Licensed identifier.  |
| `cusip` | string |  | CUSIP of the security. Licensed identifier.  |
| `ticker` | string |  | Ticker symbol, for example MSFT. Only unique within an exchange, so pass `exchange` with it.  |
| `currency` | string |  | ISO 4217 code to convert into, for example USD or EUR. Defaults to the company's own reporting currency, and the response carries the rate that was applied.  |
| `exchange` | string |  | Exchange code for `ticker`, for example NASDAQ, or a MIC code for a non-US/CA listing.  |
| `companyKey` | string |  | Exchange and ticker joined by an underscore: `NASDAQ_MSFT` for US and Canadian listings, or MIC code and ticker elsewhere, as in `XWAR_PKN`.  |
| `periodType` | string |  | Comma-separated period filter: annual, quarterly, semi-annual, ltm, ytd, latest. Defaults to annual.  |

## Details

This endpoint returns non-GAAP, management-adjusted financial metrics and period data alongside corporate statements. Requests require at least one valid company identifier, such as a Fiscal identifier (`fscl`), ticker with exchange, `companyKey`, CIK, CUSIP, ISIN, or FIGI. Users can optionally filter reporting intervals and request currency conversions.

### Use cases

- Benchmark quarterly corporate performance directly against adjusted analyst consensus estimates.
- Track custom non-GAAP management metrics and adjustments across multiple financial reporting periods.
- Convert adjusted historical earnings and operating results into a target portfolio currency.
- Isolate management exclusions from standard GAAP financial statements during earnings review.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/financials-adjusted-metrics" \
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
| `periodType` | string | No | Comma-separated period filter: annual, quarterly, semi-annual, ltm, ytd, latest. Defaults to annual. |
| `currency` | string | No | ISO 4217 code to convert into, for example USD or EUR. Defaults to the company's own reporting currency, and the response carries the rate that was applied. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "895bcbb1d9ba279818bcb4a2c20521fae484eff73d832f732f84d25c1baa927b",
      "capability": "financials/adjusted-metrics",
      "error": {
        "code": "missing_option",
        "message": "financials/adjusted-metrics requires one of fscl or companyKey or ticker or cusip or isin or figi or cik.",
        "status": 400
      },
      "feedbackRef": "aMV9ghxCDU_",
      "feedbackToken": "v1.WyI4OTViY2JiMWQ5YmEyNzk4MThiY2I0YTJjMjA1MjFmYWU0ODRlZmY3M2Q4MzJmNzMyZjg0ZDI1YzFiYWE5MjdiIiwiZmlzY2FsLWFpIiwiZmluYW5jaWFscy9hZGp1c3RlZC1tZXRyaWNzIiwxNzk3MT...",
      "provider": "fiscal-ai"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | The list of response objects returned for the requested capability. |
| `alexandria[].alexandriaId` | The unique hex-encoded tracking identifier assigned to this request execution. |
| `alexandria[].capability` | The name of the endpoint capability executed, such as `financials/adjusted-metrics`. |
| `alexandria[].error.code` | The programmatic machine-readable error string, such as `missing_option`. |
| `alexandria[].error.message` | A human-readable explanation describing why the request failed and which parameters were missing. |
| `alexandria[].error.status` | The HTTP status code associated with the error object, such as 400. |
| `alexandria[].feedbackRef` | A short alphanumeric reference token used for query tracing and feedback. |
| `alexandria[].feedbackToken` | An encoded verification token containing request context and timestamps. |
| `alexandria[].provider` | The source platform providing the adjusted financial figures (`fiscal-ai`). |

### Notes

- Requests require at least one identifier parameter: `fscl`, `companyKey`, `ticker` (alongside `exchange`), `cusip`, `isin`, `figi`, or `cik`.
- The `periodType` parameter accepts comma-separated values (`annual`, `quarterly`, `semi-annual`, `ltm`, `ytd`, `latest`) and defaults to `annual`.
- When GAAP metrics are required instead of management-adjusted values, use [fiscal-ai/financials-income-statement](/apis/fiscal-ai/financials-income-statement) or [fiscal-ai/metrics-standardized](/apis/fiscal-ai/metrics-standardized).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/financials-adjusted-metrics.json`](../../../catalog/models/fiscal-ai/financials-adjusted-metrics.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/financials-adjusted-metrics
