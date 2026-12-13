# Fiscal.ai Financials Cash Flow Statement As Reported API: pricing, parameters and code examples

`fiscal-ai/financials-cash-flow-statement-as-reported` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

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
  -d '{"model": "fiscal-ai/financials-cash-flow-statement-as-reported"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/financials-cash-flow-statement-as-reported', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/financials-cash-flow-statement-as-reported", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/financials-cash-flow-statement-as-reported", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/financials-cash-flow-statement-as-reported` with the body above minus `model`.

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

This API returns cash flow statement line items preserving the exact labels, structures, and groupings used in a company's regulatory filings. Requests require at least one valid company identifier such as fscl, companyKey, ticker, cik, cusip, isin, or figi. You can optionally filter periods using periodType or normalize monetary figures with the currency parameter.

### Use cases

- Auditing reported operating, investing, and financing cash flows directly against original source filings.
- Accessing company-specific custom line items that are collapsed in standardized financial statements.
- Verifying restated figures and checking which subsequent filing introduced the revision.
- Linking financial models directly to underlying filing document pages via source URLs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/financials-cash-flow-statement-as-reported" \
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
      "alexandriaId": "a905a1b88b0d32b0da5ecba54da142d5d47563bca9ef8fc5b7ced9beb55ca22b",
      "capability": "financials/cash-flow-statement-as-reported",
      "error": {
        "code": "missing_option",
        "message": "financials/cash-flow-statement-as-reported requires one of fscl or companyKey or ticker or cusip or isin or figi or cik.",
        "status": 400
      },
      "feedbackRef": "aLY3uVz1sir",
      "feedbackToken": "v1.WyJhOTA1YTFiODhiMGQzMmIwZGE1ZWNiYTU0ZGExNDJkNWQ0NzU2M2JjYTllZjhmYzViN2NlZDliZWI1NWNhMjJiIiwiZmlzY2FsLWFpIiwiZmluYW5jaWFscy9jYXNoLWZsb3ctc3RhdGVtZW50LWFzLX...",
      "provider": "fiscal-ai"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | Array of capability execution results and metadata. |
| `alexandria[].alexandriaId` | Unique hex-encoded string identifying the execution record. |
| `alexandria[].capability` | Name of the requested capability, here financials/cash-flow-statement-as-reported. |
| `alexandria[].error.code` | Machine-readable error category string, such as missing_option. |
| `alexandria[].error.message` | Text description detailing why the request failed and which required parameters were omitted. |
| `alexandria[].error.status` | Numeric HTTP status code representing the error state, such as 400. |
| `alexandria[].feedbackRef` | Short tracking identifier used for reporting issues with the call. |
| `alexandria[].feedbackToken` | Signed token encoding request metadata for diagnostic feedback. |
| `alexandria[].provider` | Vendor identifier providing the underlying data service. |

### Notes

- Calls require at least one company identifier; when using ticker, also pass exchange to avoid collisions across markets.
- Data reflects the latest figures on file rather than point-in-time snapshots, meaning restatements overwrite earlier numbers while flagging isRestated and citing lastSourceFilingDate.
- Because reported labels and line-item hierarchies differ between issuers, use [fiscal-ai/financials-cash-flow-statement](/apis/fiscal-ai/financials-cash-flow-statement) when cross-company metric standardization is required.
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/financials-cash-flow-statement-as-reported.json`](../../../catalog/models/fiscal-ai/financials-cash-flow-statement-as-reported.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/financials-cash-flow-statement-as-reported
