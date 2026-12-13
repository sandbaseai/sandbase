# Fiscal.ai Financials Balance Sheet As Reported API: pricing, parameters and code examples

`fiscal-ai/financials-balance-sheet-as-reported` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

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
  -d '{"model": "fiscal-ai/financials-balance-sheet-as-reported"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/financials-balance-sheet-as-reported', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/financials-balance-sheet-as-reported", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/financials-balance-sheet-as-reported", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/financials-balance-sheet-as-reported` with the body above minus `model`.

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

This API retrieves balance sheet line items—assets, liabilities, and equity—exactly as reported by a company using its original labels and filing groupings. Requests require a company identifier such as `fscl`, `companyKey`, `ticker`, `cik`, `cusip`, `isin`, or `figi`. Metrics and periods are returned together, with values linking back to source filing pages and reflecting the latest restated figures.

### Use cases

- Verify reported balance sheet accounts against original regulatory filing source documents.
- Track balance sheet restatements and changes across subsequent filing revisions.
- Extract custom, non-standard balance sheet account hierarchies defined by a specific issuer.
- Convert an issuer's reported balance sheet figures into a different currency for presentation.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/financials-balance-sheet-as-reported" \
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
      "alexandriaId": "87ebb692abd9fe0bd13fefbb9d74cf7eac791e0fd8bb4d878de90209125c2e92",
      "capability": "financials/balance-sheet-as-reported",
      "error": {
        "code": "missing_option",
        "message": "financials/balance-sheet-as-reported requires one of fscl or companyKey or ticker or cusip or isin or figi or cik.",
        "status": 400
      },
      "feedbackRef": "apnjFU8_o20",
      "feedbackToken": "v1.WyI4N2ViYjY5MmFiZDlmZTBiZDEzZmVmYmI5ZDc0Y2Y3ZWFjNzkxZTBmZDhiYjRkODc4ZGU5MDIwOTEyNWMyZTkyIiwiZmlzY2FsLWFpIiwiZmluYW5jaWFscy9iYWxhbmNlLXNoZWV0LWFzLXJlcG9ydG...",
      "provider": "fiscal-ai"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | A list containing capability response payloads and execution metadata. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier generated for this request execution. |
| `alexandria[].capability` | The capability name invoked by the request, identifying the specific endpoint. |
| `alexandria[].error.code` | Error code string returned when a request fails validation, such as missing_option. |
| `alexandria[].error.message` | Explanation of the validation failure detailing which parameters were required. |
| `alexandria[].error.status` | HTTP status code integer representing the error state. |
| `alexandria[].feedbackRef` | Short alphanumeric tracking token used to reference this specific request. |
| `alexandria[].feedbackToken` | Signed feedback string capturing execution context for tracing and support. |
| `alexandria[].provider` | Identifier of the data provider fulfilling the capability request. |

### Notes

- At least one company identifier (`fscl`, `companyKey`, `ticker`, `cik`, `cusip`, `isin`, or `figi`) must be supplied in the request body; passing `ticker` also requires passing `exchange`.
- Because metrics use company-specific terminology and structures, cross-company comparisons require normalized figures from [fiscal-ai/financials-balance-sheet](/apis/fiscal-ai/financials-balance-sheet).
- Figures are not point-in-time; restated periods overwrite earlier values, flagged with `isRestated` and the date of the revision in `lastSourceFilingDate`.
- The `periodType` parameter defaults to `annual` if omitted, but accepts values such as `quarterly`, `semi-annual`, `ltm`, `ytd`, or `latest`.
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/financials-balance-sheet-as-reported.json`](../../../catalog/models/fiscal-ai/financials-balance-sheet-as-reported.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/financials-balance-sheet-as-reported
