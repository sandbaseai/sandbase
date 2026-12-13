# Fiscal.ai Company Segments and Kpis API: pricing, parameters and code examples

`fiscal-ai/company-segments-and-kpis` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.06 per call · **Modes:** sync

Call for the numbers a business is actually run on - segment revenue, units, subscribers - which never reach the three statements.

## Pricing

- **$0.06 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/company-segments-and-kpis"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/company-segments-and-kpis', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/company-segments-and-kpis", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/company-segments-and-kpis", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/company-segments-and-kpis` with the body above minus `model`.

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

This API returns reported business segment breakdowns and operational KPIs, such as subscriber counts, unit volumes, or division revenue, that are not captured directly in core financial statements. Requests require at least one company identifier, such as `fscl`, `companyKey`, `ticker` (with `exchange`), `cik`, `cusip`, `isin`, or `figi`. Optional parameters allow filtering by period type and converting amounts to a target ISO 4217 currency.

### Use cases

- Extracting subscriber additions and active customer counts disclosed in quarterly filings.
- Measuring revenue and operating profit contributions across distinct geographic or business segments.
- Tracking physical operational units, such as store counts or product deliveries, over sequential reporting periods.
- Modeling division-level performance to supplement top-line income statement analyses.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/company-segments-and-kpis" \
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
      "alexandriaId": "e9c45214dd8285806e385078e1f030df5aa00cf58c51a95351934c0fe56ad3ee",
      "capability": "company/segments-and-kpis",
      "error": {
        "code": "missing_option",
        "message": "company/segments-and-kpis requires one of fscl or companyKey or ticker or cusip or isin or figi or cik.",
        "status": 400
      },
      "feedbackRef": "aVe-vpPKuqq",
      "feedbackToken": "v1.WyJlOWM0NTIxNGRkODI4NTgwNmUzODUwNzhlMWYwMzBkZjVhYTAwY2Y1OGM1MWE5NTM1MTkzNGMwZmU1NmFkM2VlIiwiZmlzY2FsLWFpIiwiY29tcGFueS9zZWdtZW50cy1hbmQta3BpcyIsMTc5NzE1MD...",
      "provider": "fiscal-ai"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of provider responses and execution metadata for the request. |
| `alexandria[].alexandriaId` | Unique hex-encoded tracking identifier for the execution record. |
| `alexandria[].capability` | The endpoint capability name invoked, matching `company/segments-and-kpis`. |
| `alexandria[].error.code` | Machine-readable error string, such as `missing_option` when required parameters are omitted. |
| `alexandria[].error.message` | Plain-text explanation describing why the request failed and which required options were missing. |
| `alexandria[].error.status` | HTTP status code associated with the error condition, such as 400. |
| `alexandria[].feedbackRef` | Reference string used to track and report issues for this specific query. |
| `alexandria[].provider` | Name of the upstream data provider handling the request. |

### Notes

- At least one identifier must be passed in the request: `fscl`, `companyKey`, `ticker` (with `exchange`), `cik`, `cusip`, `isin`, or `figi`.
- The `periodType` parameter defaults to `annual` and accepts comma-separated values including `quarterly`, `semi-annual`, `ltm`, `ytd`, and `latest`.
- Disclosed segment and KPI coverage varies widely by company; for standard statutory line items, use [fiscal-ai/financials-income-statement](/apis/fiscal-ai/financials-income-statement).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/company-segments-and-kpis.json`](../../../catalog/models/fiscal-ai/company-segments-and-kpis.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/company-segments-and-kpis
