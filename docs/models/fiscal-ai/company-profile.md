# Fiscal.ai Company Profile API: pricing, parameters and code examples

`fiscal-ai/company-profile` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.06 per call · **Modes:** sync

Call first when starting from a company name or ticker: it returns every other identifier, so one call here makes the rest of this provider addressable.

## Pricing

- **$0.06 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/company-profile"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/company-profile', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/company-profile", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/company-profile", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/company-profile` with the body above minus `model`.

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

This endpoint returns comprehensive profile details for a single company, including its peer group and secondary listings across exchanges. It requires at least one valid company or security identifier, such as `fscl`, `companyKey`, `ticker`, `cusip`, `isin`, `figi`, or `cik`. Resolving a company here first yields the identifiers required to query downstream endpoints across this provider.

### Use cases

- Resolve a common ticker symbol or exchange code into a stable `fscl` identifier to use across subsequent API requests.
- Retrieve secondary listings and exchange mappings for cross-listed international securities.
- Identify peer companies associated with a target entity for comparative benchmarking.
- Map licensed identifiers like CUSIP, ISIN, or FIGI directly to an SEC Central Index Key (CIK) or ticker.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/company-profile" \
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
      "alexandriaId": "a4d707772b79bedddaf98d05d3fb63dca2bc01b7f9f945ae6607858c2b300ea3",
      "capability": "company/profile",
      "error": {
        "code": "missing_option",
        "message": "company/profile requires one of fscl or companyKey or ticker or cusip or isin or figi or cik.",
        "status": 400
      },
      "feedbackRef": "aeAxDMFsCAA",
      "feedbackToken": "v1.WyJhNGQ3MDc3NzJiNzliZWRkZGFmOThkMDVkM2ZiNjNkY2EyYmMwMWI3ZjlmOTQ1YWU2NjA3ODU4YzJiMzAwZWEzIiwiZmlzY2FsLWFpIiwiY29tcGFueS9wcm9maWxlIiwxNzk3MTUwNTY0XQ.BEj-t53...",
      "provider": "fiscal-ai"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | The list of response items containing execution status, results, or error objects for the query. |
| `alexandria[].alexandriaId` | Unique hex-encoded string identifier for the execution of the request. |
| `alexandria[].capability` | The specific capability name invoked for the request, such as `company/profile`. |
| `alexandria[].provider` | The upstream provider key handling the data request, here `fiscal-ai`. |
| `alexandria[].error.code` | Machine-readable error slug indicating why the request failed, such as `missing_option`. |
| `alexandria[].error.message` | Human-readable explanation of the validation or lookup failure. |
| `alexandria[].error.status` | HTTP status code integer representing the error state, such as 400. |
| `alexandria[].feedbackRef` | Short alphanumeric reference string used for logging and tracking issue reports. |
| `alexandria[].feedbackToken` | Opaque signed string token used to report issues or track the execution context. |

### Notes

- Requests require at least one identifier among `fscl`, `companyKey`, `ticker`, `cusip`, `isin`, `figi`, or `cik`; omitting all identifiers results in a 400 `missing_option` error.
- When querying by `ticker`, supply the `exchange` parameter alongside it to disambiguate identical tickers across different exchanges.
- Use the returned `fscl` identifier for persistent tracking across subsequent requests, such as pulling financial statements via [fiscal-ai/financials-income-statement](/apis/fiscal-ai/financials-income-statement) or [fiscal-ai/financials-balance-sheet](/apis/fiscal-ai/financials-balance-sheet).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/company-profile.json`](../../../catalog/models/fiscal-ai/company-profile.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/company-profile
