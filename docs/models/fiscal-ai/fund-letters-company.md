# Fiscal.ai Fund Letters Company API: pricing, parameters and code examples

`fiscal-ai/fund-letters-company` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Call for the qualitative case on a company as professional investors put it, with the stance and conviction attached.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/fund-letters-company"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/fund-letters-company', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/fund-letters-company", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/fund-letters-company", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/fund-letters-company` with the body above minus `model`.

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

The Fiscal.ai Fund Letters Company endpoint returns qualitative commentary, investment theses, and conviction stances expressed about a specific company across published investor fund letters. Requests require at least one entity identifier, such as the proprietary `fscl` identifier, `companyKey`, `cik`, `isin`, `cusip`, `figi`, or a `ticker` combined with `exchange`. It provides institutional qualitative sentiment rather than raw financial reporting figures.

### Use cases

- Compile historical bull and bear investment theses published by hedge funds and asset managers on an individual stock.
- Track changes in professional investor sentiment and conviction levels across quarterly or annual fund updates.
- Enrich equity research and investment committee memos with third-party qualitative perspectives on a company.
- Analyze past investor perceptions and strategic concerns ahead of initiating a new position in a target firm.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/fund-letters-company" \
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
      "alexandriaId": "5aed9c737d408b19c492858e3c3a888201be5fe2957e38b62a25a39ad973ec8e",
      "capability": "fund-letters/company",
      "error": {
        "code": "missing_option",
        "message": "fund-letters/company requires one of fscl or companyKey or ticker or cusip or isin or figi or cik.",
        "status": 400
      },
      "feedbackRef": "aU_X_gU1qWV",
      "feedbackToken": "v1.WyI1YWVkOWM3MzdkNDA4YjE5YzQ5Mjg1OGUzYzNhODg4MjAxYmU1ZmUyOTU3ZTM4YjYyYTI1YTM5YWQ5NzNlYzhlIiwiZmlzY2FsLWFpIiwiZnVuZC1sZXR0ZXJzL2NvbXBhbnkiLDE3OTcxNTA1Nzld.a...",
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
| `alexandria[].alexandriaId` | Hexadecimal identifier uniquely assigned to the specific query execution. |
| `alexandria[].capability` | The capability name corresponding to this request, such as `fund-letters/company`. |
| `alexandria[].error.code` | Machine-readable error classification string indicating why the request failed. |
| `alexandria[].error.message` | Human-readable explanation of missing parameters or execution issues. |
| `alexandria[].error.status` | HTTP status code representing the outcome of the capability request. |
| `alexandria[].feedbackRef` | Alphanumeric reference string used for logging and tracking request feedback. |
| `alexandria[].provider` | Internal source system name handling the capability execution. |

### Notes

- Requests fail with a 400 status if at least one company identifier is not supplied: provide `fscl`, `companyKey`, `ticker`, `cusip`, `isin`, `figi`, or `cik`.
- Prefer `fscl` for tracking companies through ticker symbol changes and exchange relistings, or format `companyKey` as `{EXCHANGE}_{TICKER}` (such as `NASDAQ_MSFT`).
- If passing `ticker`, always pair it with the corresponding `exchange` code to prevent ambiguous symbol collisions.
- Use [fiscal-ai/fund-letters-companies](/apis/fiscal-ai/fund-letters-companies) to check which companies have recorded fund letters, or fetch full letter texts via [fiscal-ai/fund-letters-detail](/apis/fiscal-ai/fund-letters-detail).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/fund-letters-company.json`](../../../catalog/models/fiscal-ai/fund-letters-company.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/fund-letters-company
