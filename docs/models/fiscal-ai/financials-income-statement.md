# Fiscal.ai Financials Income Statement API: pricing, parameters and code examples

`fiscal-ai/financials-income-statement` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.002 per call · **Modes:** sync

Call when comparing companies, screening, or computing anything that has to mean the same thing across two filers.

## Pricing

- **$0.002 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/financials-income-statement"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/financials-income-statement', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/financials-income-statement", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/financials-income-statement", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/financials-income-statement` with the body above minus `model`.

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
| `includeReportingTemplates` | boolean |  | Include which reporting templates each standardized metric belongs to.  |
| `includeMappingAlternatives` | boolean |  | Include the alternative as-reported line items that could have mapped to each standardized metric, which is how a mapping decision is audited.  |

## Details

This API returns standardized income statement data mapped onto a uniform schema across companies, pairing a metric dictionary with period values. Requests require at least one company identifier, such as `fscl`, `companyKey`, `ticker` (with `exchange`), `cik`, `cusip`, `isin`, or `figi`.

### Use cases

- Compare revenue, gross margins, and operating income across peer companies using a unified schema.
- Screen for companies meeting specific profitability thresholds across trailing twelve months or annual filings.
- Audit line-item standardizations by tracing standardized figures back to the company's original as-reported lines.
- Retrieve the latest restated financial periods alongside tracking metadata for financial model updates.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/financials-income-statement" \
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
| `includeReportingTemplates` | boolean | No | Include which reporting templates each standardized metric belongs to. |
| `includeMappingAlternatives` | boolean | No | Include the alternative as-reported line items that could have mapped to each standardized metric, which is how a mapping decision is audited. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "56934a97f56c801bea111a4a3c039d6050e1dfc2788f05a1ab994fcf8ddcd8aa",
      "capability": "financials/income-statement",
      "error": {
        "code": "missing_option",
        "message": "financials/income-statement requires one of fscl or companyKey or ticker or cusip or isin or figi or cik.",
        "status": 400
      },
      "feedbackRef": "a1fx11RZxU6",
      "feedbackToken": "v1.WyI1NjkzNGE5N2Y1NmM4MDFiZWExMTFhNGEzYzAzOWQ2MDUwZTFkZmMyNzg4ZjA1YTFhYjk5NGZjZjhkZGNkOGFhIiwiZmlzY2FsLWFpIiwiZmluYW5jaWFscy9pbmNvbWUtc3RhdGVtZW50IiwxNzk3MT...",
      "provider": "fiscal-ai"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | Array of response items representing the outcome or payload for each requested operation. |
| `alexandria[].alexandriaId` | Unique hex-encoded string identifying the execution trace for the request. |
| `alexandria[].capability` | Identifier of the specific endpoint capability executed, such as `financials/income-statement`. |
| `alexandria[].error.code` | Machine-readable error string indicating why the request could not be processed. |
| `alexandria[].error.message` | Human-readable description detailing validation errors or missing mandatory parameters. |
| `alexandria[].error.status` | Standard HTTP status code associated with the error response. |
| `alexandria[].feedbackRef` | Short alphanumeric identifier used for operational tracking and feedback support. |
| `alexandria[].provider` | Vendor string indicating the upstream data source for the capability. |
| `creditsCost` | Integer indicating the total balance cost consumed by this API call. |

### Notes

- Requests require at least one identifier among `fscl`, `companyKey`, `ticker`, `cusip`, `isin`, `figi`, or `cik`. If supplying `ticker`, `exchange` must also be provided.
- Data reflects the latest filing on record rather than point-in-time snapshots, meaning figures automatically incorporate restatements flagged by `isRestated`.
- If raw, non-standardized financial line items are required instead, call [fiscal-ai/financials-income-statement-as-reported](/apis/fiscal-ai/financials-income-statement-as-reported).
- Periods can be filtered via `periodType` using comma-separated values like `annual`, `quarterly`, `semi-annual`, `ltm`, `ytd`, or `latest` (defaults to `annual`).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/financials-income-statement.json`](../../../catalog/models/fiscal-ai/financials-income-statement.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/financials-income-statement
