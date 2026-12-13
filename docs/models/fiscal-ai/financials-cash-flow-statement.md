# Fiscal.ai Financials Cash Flow Statement API: pricing, parameters and code examples

`fiscal-ai/financials-cash-flow-statement` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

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
  -d '{"model": "fiscal-ai/financials-cash-flow-statement"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/financials-cash-flow-statement', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/financials-cash-flow-statement", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/financials-cash-flow-statement", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/financials-cash-flow-statement` with the body above minus `model`.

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

This API returns standardized cash flow statement data mapped onto a common schema covering operating, investing, and financing activities. Requests require at least one company identifier such as `fscl`, `companyKey`, `ticker` (with `exchange`), `cik`, `isin`, `cusip`, or `figi`. Optional parameters allow filtering by period type and converting values to a specified target currency.

### Use cases

- Screening and benchmarking operating cash flow and capital expenditures across peer companies on a normalized basis.
- Auditing standardized financial items against the filer's underlying as-reported line items.
- Feeding cash flow metrics into automated valuation models and corporate financial analysis pipelines.
- Tracking multi-period cash burn and financing flows across annual, quarterly, or trailing twelve month (LTM) intervals.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/financials-cash-flow-statement" \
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
      "alexandriaId": "dcde50d72ee92525e9981460e05d42bd44fc065db221c5efb85223f26fc74f98",
      "capability": "financials/cash-flow-statement",
      "error": {
        "code": "missing_option",
        "message": "financials/cash-flow-statement requires one of fscl or companyKey or ticker or cusip or isin or figi or cik.",
        "status": 400
      },
      "feedbackRef": "aUVTitNWQhZ",
      "feedbackToken": "v1.WyJkY2RlNTBkNzJlZTkyNTI1ZTk5ODE0NjBlMDVkNDJiZDQ0ZmMwNjVkYjIyMWM1ZWZiODUyMjNmMjZmYzc0Zjk4IiwiZmlzY2FsLWFpIiwiZmluYW5jaWFscy9jYXNoLWZsb3ctc3RhdGVtZW50IiwxNz...",
      "provider": "fiscal-ai"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of responses or execution results generated for the capability request. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal execution identifier for the request. |
| `alexandria[].capability` | The capability name invoked, here `financials/cash-flow-statement`. |
| `alexandria[].error.code` | Machine-readable error string indicating why the request was rejected, such as `missing_option`. |
| `alexandria[].error.message` | Human-readable description of the error explaining the missing or invalid parameters. |
| `alexandria[].error.status` | HTTP status code integer representing the error state, such as 400. |
| `alexandria[].provider` | Identifier of the data provider fulfilling the request. |

### Notes

- At least one identifier must be provided: `fscl`, `companyKey`, `ticker` (with `exchange`), `cusip`, `isin`, `figi`, or `cik`.
- Data reflects the latest available filings rather than point-in-time archives; periods with restatements return the updated values alongside an `isRestated` flag and `lastSourceFilingDate`.
- For original unstandardized line items as filed with the regulator, use [fiscal-ai/financials-cash-flow-statement-as-reported](/apis/fiscal-ai/financials-cash-flow-statement-as-reported).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/financials-cash-flow-statement.json`](../../../catalog/models/fiscal-ai/financials-cash-flow-statement.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/financials-cash-flow-statement
