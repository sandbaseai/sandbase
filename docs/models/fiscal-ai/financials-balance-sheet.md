# Fiscal.ai Financials Balance Sheet API: pricing, parameters and code examples

`fiscal-ai/financials-balance-sheet` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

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
  -d '{"model": "fiscal-ai/financials-balance-sheet"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/financials-balance-sheet', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/financials-balance-sheet", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/financials-balance-sheet", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/financials-balance-sheet` with the body above minus `model`.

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

This API returns standardized balance sheet data, mapping reported assets, liabilities, and equity items onto a common cross-company schema. Each request requires at least one company identifier, such as a Fiscal.ai ID (`fscl`), ticker with exchange, CIK, or a security identifier like ISIN or CUSIP. Output values represent the latest reported or restated figures rather than point-in-time snapshots.

### Use cases

- Compare balance sheet leverage and capital structure metrics across companies operating under different reporting templates.
- Screen for companies that meet specific liquidity, working capital, or asset thresholds across multiple global exchanges.
- Audit standardized financial metrics by inspecting the original as-reported line items mapped behind each figure.
- Extract latest restated annual or quarterly balance sheet histories for fundamental valuation models.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/financials-balance-sheet" \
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
      "alexandriaId": "763e1be21d69b64e7c30ba0d6867ac139590ecbdbd9b7d2ca81c33239670639b",
      "capability": "financials/balance-sheet",
      "error": {
        "code": "missing_option",
        "message": "financials/balance-sheet requires one of fscl or companyKey or ticker or cusip or isin or figi or cik.",
        "status": 400
      },
      "feedbackRef": "aWuGLrzsDMc",
      "feedbackToken": "v1.WyI3NjNlMWJlMjFkNjliNjRlN2MzMGJhMGQ2ODY3YWMxMzk1OTBlY2JkYmQ5YjdkMmNhODFjMzMyMzk2NzA2MzliIiwiZmlzY2FsLWFpIiwiZmluYW5jaWFscy9iYWxhbmNlLXNoZWV0IiwxNzk3MTUwNT...",
      "provider": "fiscal-ai"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | Array of result envelopes containing response metadata, status details, or error payloads for the requested operation. |
| `alexandria[].alexandriaId` | Unique hex-encoded execution identifier generated for the specific API transaction. |
| `alexandria[].capability` | The specific capability invoked by the request, represented here as `financials/balance-sheet`. |
| `alexandria[].error` | Object containing error details returned when a required parameter is missing or an execution failure occurs. |
| `alexandria[].error.code` | Machine-readable string categorizing the error, such as `missing_option`. |
| `alexandria[].error.message` | Human-readable explanation of why the request failed and which input identifiers were expected. |
| `alexandria[].error.status` | Standard HTTP error status code representing the outcome of the request, such as 400. |
| `alexandria[].feedbackRef` | Short diagnostic string used to reference this specific execution for support and tracing. |
| `alexandria[].provider` | Name of the upstream data engine providing the financial balance sheet figures, returned as `fiscal-ai`. |

### Notes

- Requests fail with HTTP 400 if you do not supply at least one valid identifier: `fscl`, `companyKey`, `ticker` (with `exchange`), `cusip`, `isin`, `figi`, or `cik`.
- If point-in-time original filings without restatements are required, query [fiscal-ai/financials-balance-sheet-as-reported](/apis/fiscal-ai/financials-balance-sheet-as-reported) instead.
- Period filters accept comma-separated tokens including `annual`, `quarterly`, `semi-annual`, `ltm`, `ytd`, and `latest`, defaulting to `annual` when omitted.
- Currency conversion is supported by passing an ISO 4217 code into `currency`; otherwise, metrics are returned in the entity's native filing currency.
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/financials-balance-sheet.json`](../../../catalog/models/fiscal-ai/financials-balance-sheet.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/financials-balance-sheet
