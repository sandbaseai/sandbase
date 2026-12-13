# Fiscal.ai Company Shares Outstanding API: pricing, parameters and code examples

`fiscal-ai/company-shares-outstanding` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.06 per call · **Modes:** sync

Call when a per-share figure has to be computed, or when a dual-class structure means the headline share count is misleading.

## Pricing

- **$0.06 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/company-shares-outstanding"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/company-shares-outstanding', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/company-shares-outstanding", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/company-shares-outstanding", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/company-shares-outstanding` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key. Use when a company has no ticker, or after a rename.  |
| `figi` | string |  | OpenFIGI identifier of the security. Licensed identifier.  |
| `fscl` | string |  | Fiscal.ai's stable company identifier, the `companyFiscalIdentifier` field. The only identifier that survives a ticker change or a relisting, so prefer it when carrying a company between calls.  |
| `isin` | string |  | ISIN of the security. Licensed identifier.  |
| `cusip` | string |  | CUSIP of the security. Licensed identifier.  |
| `ticker` | string |  | Ticker symbol, for example MSFT. Only unique within an exchange, so pass `exchange` with it.  |
| `exchange` | string |  | Exchange code for `ticker`, for example NASDAQ, or a MIC code for a non-US/CA listing.  |
| `companyKey` | string |  | Exchange and ticker joined by an underscore: `NASDAQ_MSFT` for US and Canadian listings, or MIC code and ticker elsewhere, as in `XWAR_PKN`.  |

## Details

This endpoint returns the latest reported share counts for a company, broken down by share class as of the most recent regulatory filing. Requests require at least one valid company or security identifier, such as `fscl`, `companyKey`, `ticker`, `cik`, `cusip`, `isin`, or `figi`.

### Use cases

- Calculate current per-share financial figures using the most recent filing share count.
- Evaluate voting power and dilution in companies with dual-class or multi-class share structures.
- Determine exact class-level share totals to calculate accurate market capitalizations.
- Verify total share capital changes following recent periodic reports.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/company-shares-outstanding" \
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

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "4a8a5b388b8693d3f16a64ce02437d84c65600d0cd665a37e75719b621473111",
      "capability": "company/shares-outstanding",
      "error": {
        "code": "missing_option",
        "message": "company/shares-outstanding requires one of fscl or companyKey or ticker or cusip or isin or figi or cik.",
        "status": 400
      },
      "feedbackRef": "avnlzVQMmwS",
      "feedbackToken": "v1.WyI0YThhNWIzODhiODY5M2QzZjE2YTY0Y2UwMjQzN2Q4NGM2NTYwMGQwY2Q2NjVhMzdlNzU3MTliNjIxNDczMTExIiwiZmlzY2FsLWFpIiwiY29tcGFueS9zaGFyZXMtb3V0c3RhbmRpbmciLDE3OTcxNT...",
      "provider": "fiscal-ai"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of response objects returned for the queried capabilities. |
| `alexandria[].alexandriaId` | Unique hex-encoded tracking identifier for the execution of the request. |
| `alexandria[].capability` | Name of the requested endpoint capability, here `company/shares-outstanding`. |
| `alexandria[].error` | Error details returned when the request fails validation or processing. |
| `alexandria[].error.code` | Machine-readable error classification string, such as `missing_option`. |
| `alexandria[].error.message` | Human-readable explanation of why the API request failed. |
| `alexandria[].error.status` | HTTP status code corresponding to the error, such as 400. |
| `alexandria[].feedbackRef` | Reference key used to link client feedback with this specific execution. |
| `alexandria[].provider` | Internal vendor identifier that processed the capability, here `fiscal-ai`. |

### Notes

- You must provide at least one identifier among `fscl`, `companyKey`, `ticker`, `cusip`, `isin`, `figi`, or `cik`; omitting all identifiers returns a 400 `missing_option` error.
- When looking up by `ticker`, always pass `exchange` to avoid ambiguous matches across global venues.
- This endpoint provides a point-in-time snapshot as of the latest filing rather than a historical time series.
- To look up historical market valuation ratios that incorporate share counts over time, query [fiscal-ai/ratios-series](/apis/fiscal-ai/ratios-series) or verify core profile details with [fiscal-ai/company-profile](/apis/fiscal-ai/company-profile).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/company-shares-outstanding.json`](../../../catalog/models/fiscal-ai/company-shares-outstanding.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/company-shares-outstanding
