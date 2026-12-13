# Fiscal.ai Financials Income Statement As Reported API: pricing, parameters and code examples

`fiscal-ai/financials-income-statement-as-reported` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.06 per call · **Modes:** sync

Call when fidelity to the filing matters more than comparability: the labels and groupings are the company's own, so two companies cannot be lined up against each other.

## Pricing

- **$0.06 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/financials-income-statement-as-reported"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/financials-income-statement-as-reported', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/financials-income-statement-as-reported", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/financials-income-statement-as-reported", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/financials-income-statement-as-reported` with the body above minus `model`.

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

Returns income statement line items exactly as reported by a company in its regulatory filings, preserving original labels and groupings. Each response provides a metrics dictionary alongside periods keyed by metric identifiers, reflecting the latest figures on file including any restatements. Requests require at least one company identifier, such as `fscl`, `companyKey`, `ticker`, `cik`, `isin`, `cusip`, or `figi`.

### Use cases

- Verify specific income statement disclosures and line-item descriptions against original regulatory filings.
- Trace reported revenue and expense breakdowns back to source filing pages via embedded document links.
- Monitor restatements in historic accounting periods using `isRestated` flags and filing dates.
- Inspect unique company-specific operational metrics that are excluded from standardized financial models.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/financials-income-statement-as-reported" \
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
      "alexandriaId": "1bea998725e74e20b834ab2eb1bda91d37d05a42ed76c41f6010be0e1ba6d0fd",
      "capability": "financials/income-statement-as-reported",
      "error": {
        "code": "missing_option",
        "message": "financials/income-statement-as-reported requires one of fscl or companyKey or ticker or cusip or isin or figi or cik.",
        "status": 400
      },
      "feedbackRef": "aSAlTIR7eKa",
      "feedbackToken": "v1.WyIxYmVhOTk4NzI1ZTc0ZTIwYjgzNGFiMmViMWJkYTkxZDM3ZDA1YTQyZWQ3NmM0MWY2MDEwYmUwZTFiYTZkMGZkIiwiZmlzY2FsLWFpIiwiZmluYW5jaWFscy9pbmNvbWUtc3RhdGVtZW50LWFzLXJlcG...",
      "provider": "fiscal-ai"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing the capability execution results or error details for the query. |
| `alexandria[].alexandriaId` | Unique tracking hash assigned to this specific execution request. |
| `alexandria[].capability` | The specific API capability invoked, in this case `financials/income-statement-as-reported`. |
| `alexandria[].error` | Object containing error details returned when required parameters are missing or invalid. |
| `alexandria[].error.code` | Machine-readable string identifier for the error, such as `missing_option`. |
| `alexandria[].error.message` | Human-readable explanation describing the cause of the request failure. |
| `alexandria[].error.status` | Standard HTTP status code corresponding to the error, such as 400. |
| `alexandria[].feedbackRef` | Short reference string used to identify this transaction in support or feedback inquiries. |
| `alexandria[].feedbackToken` | Signed token encoding request metadata for debugging and feedback processing. |

### Notes

- Requires at least one entity identifier: `fscl`, `companyKey`, `ticker` (with `exchange`), `cusip`, `isin`, `figi`, or `cik`.
- Labels and structures match the company's disclosure directly and cannot be compared across different entities; use [fiscal-ai/financials-income-statement](/apis/fiscal-ai/financials-income-statement) for standardized comparison across companies.
- Values represent the latest reported data on file rather than point-in-time snapshots; restated periods are marked by `isRestated` and reference `lastSourceFilingDate`.
- `periodType` filters by period frequency (`annual`, `quarterly`, `semi-annual`, `ltm`, `ytd`, `latest`) and defaults to `annual`.
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/financials-income-statement-as-reported.json`](../../../catalog/models/fiscal-ai/financials-income-statement-as-reported.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/financials-income-statement-as-reported
