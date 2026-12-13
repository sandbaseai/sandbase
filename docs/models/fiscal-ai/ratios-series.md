# Fiscal.ai Ratios Series API: pricing, parameters and code examples

`fiscal-ai/ratios-series` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Call for valuation, margin and leverage ratios already computed against the reported statements, rather than recomputing them from financials and risking a different denominator.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/ratios-series"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/ratios-series', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/ratios-series", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/ratios-series", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/ratios-series` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key. Use when a company has no ticker, or after a rename.  |
| `figi` | string |  | OpenFIGI identifier of the security. Licensed identifier.  |
| `fscl` | string |  | Fiscal.ai's stable company identifier, the `companyFiscalIdentifier` field. The only identifier that survives a ticker change or a relisting, so prefer it when carrying a company between calls.  |
| `isin` | string |  | ISIN of the security. Licensed identifier.  |
| `cusip` | string |  | CUSIP of the security. Licensed identifier.  |
| `ticker` | string |  | Ticker symbol, for example MSFT. Only unique within an exchange, so pass `exchange` with it.  |
| `ratioId` | string |  | Restrict to one ratio by id. Omit for every supported ratio. Ids come from metrics/ratios-list.  |
| `currency` | string |  | ISO 4217 code to convert into, for example USD or EUR. Defaults to the company's own reporting currency, and the response carries the rate that was applied.  |
| `exchange` | string |  | Exchange code for `ticker`, for example NASDAQ, or a MIC code for a non-US/CA listing.  |
| `companyKey` | string |  | Exchange and ticker joined by an underscore: `NASDAQ_MSFT` for US and Canadian listings, or MIC code and ticker elsewhere, as in `XWAR_PKN`.  |
| `periodType` | string |  | Comma-separated period filter: annual, quarterly, semi-annual, ltm, ytd, latest. Defaults to annual.  |

## Details

The Fiscal.ai Ratios Series API provides historical valuation, margin, and leverage ratios calculated across reporting periods for a specific company. Requests require at least one valid company identifier, such as `fscl`, `companyKey`, `ticker`, or `cik`. Optional parameters allow filtering by period type, target currency, or specific ratio ID.

### Use cases

- Retrieve historical operating and gross margin trends across consecutive annual reporting periods.
- Evaluate changes in leverage and solvency ratios without manually recalculating balance sheet denominators.
- Monitor quarterly return on equity and return on assets metrics for comparative financial modeling.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/ratios-series" \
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
| `ratioId` | string | No | Restrict to one ratio by id. Omit for every supported ratio. Ids come from metrics/ratios-list. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "3caf19cbda77d7b7949deeee13a7b64ee873b29047f33e403abf3b9fc4fbe8b5",
      "capability": "ratios/series",
      "error": {
        "code": "missing_option",
        "message": "ratios/series requires one of fscl or companyKey or ticker or cusip or isin or figi or cik.",
        "status": 400
      },
      "feedbackRef": "a-T9Dk2dgl0",
      "feedbackToken": "v1.WyIzY2FmMTljYmRhNzdkN2I3OTQ5ZGVlZWUxM2E3YjY0ZWU4NzNiMjkwNDdmMzNlNDAzYWJmM2I5ZmM0ZmJlOGI1IiwiZmlzY2FsLWFpIiwicmF0aW9zL3NlcmllcyIsMTc5NzE1MDU2OV0.azXEO6iw85...",
      "provider": "fiscal-ai"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | Array containing response objects from the provider execution. |
| `alexandria[].alexandriaId` | Unique hex-encoded string identifying the execution trace for the request. |
| `alexandria[].capability` | The specific endpoint or capability executed, here returning `ratios/series`. |
| `alexandria[].error` | Object containing error details if the request failed or was improperly parameterized. |
| `alexandria[].error.code` | Machine-readable string categorizing the error, such as `missing_option`. |
| `alexandria[].error.message` | Human-readable description explaining why the request failed and which required options are missing. |
| `alexandria[].error.status` | HTTP status code representing the error condition, such as 400. |
| `alexandria[].provider` | Identifier string of the downstream data provider, returning `fiscal-ai`. |

### Notes

- At least one primary identifier is strictly required: `fscl`, `companyKey`, `ticker` (with `exchange`), `cusip`, `isin`, `figi`, or `cik`.
- The `periodType` parameter accepts a comma-separated list of values such as `annual`, `quarterly`, `semi-annual`, `ltm`, `ytd`, or `latest`, defaulting to `annual`.
- To look up valid identifiers for the `ratioId` filter parameter, use the [fiscal-ai/metrics-ratios-list](/apis/fiscal-ai/metrics-ratios-list) endpoint.
- For daily valuation metrics rather than per-period reporting figures, see [fiscal-ai/ratios-daily](/apis/fiscal-ai/ratios-daily).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/ratios-series.json`](../../../catalog/models/fiscal-ai/ratios-series.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/ratios-series
