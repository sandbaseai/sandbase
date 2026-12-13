# Fiscal.ai Ownership Insider Transactions API: pricing, parameters and code examples

`fiscal-ai/ownership-insider-transactions` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Call to see insider activity over time.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/ownership-insider-transactions"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/ownership-insider-transactions', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/ownership-insider-transactions", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/ownership-insider-transactions", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/ownership-insider-transactions` with the body above minus `model`.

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
| `pageSize` | number |  | Rows per page, up to 250. Defaults to 250; page for more.  |
| `companyKey` | string |  | Exchange and ticker joined by an underscore: `NASDAQ_MSFT` for US and Canadian listings, or MIC code and ticker elsewhere, as in `XWAR_PKN`.  |
| `pageNumber` | number |  | Page number, 1-indexed.  |
| `includeInactive` | boolean |  | Include holders marked inactive. Hidden by default; holders removed by an analyst override stay hidden either way.  |

## Details

This endpoint returns historical insider transaction records for a specified company, delivering one transaction per row alongside pagination metadata. Requests require at least one valid company identifier, such as a Fiscal identifier (`fscl`), ticker with exchange, CIK, CUSIP, ISIN, or FIGI. It is used to track insider buying, selling, option exercises, and tax-related share disposals over time.

### Use cases

- Track open-market share purchases by company executives and board members.
- Distinguish non-market events like option exercises and tax withholdings from direct market sales.
- Monitor aggregate executive sentiment across multiple reporting quarters.
- Audit individual insider transactions to verify statutory regulatory filing consistency.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/ownership-insider-transactions" \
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
| `includeInactive` | boolean | No | Include holders marked inactive. Hidden by default; holders removed by an analyst override stay hidden either way. |
| `pageNumber` | number | No | Page number, 1-indexed. |
| `pageSize` | number | No | Rows per page, up to 250. Defaults to 250; page for more. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "0c92d3165cf9655023867fa99519f04b504a9d197f2175fef34a540bd84a665f",
      "capability": "ownership/insider-transactions",
      "error": {
        "code": "missing_option",
        "message": "ownership/insider-transactions requires one of fscl or companyKey or ticker or cusip or isin or figi or cik.",
        "status": 400
      },
      "feedbackRef": "ajJLTpbD6fz",
      "feedbackToken": "v1.WyIwYzkyZDMxNjVjZjk2NTUwMjM4NjdmYTk5NTE5ZjA0YjUwNGE5ZDE5N2YyMTc1ZmVmMzRhNTQwYmQ4NGE2NjVmIiwiZmlzY2FsLWFpIiwib3duZXJzaGlwL2luc2lkZXItdHJhbnNhY3Rpb25zIiwxNz...",
      "provider": "fiscal-ai"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | The list of response payloads returned by the provider wrapper for the requested operation. |
| `alexandria[].alexandriaId` | Unique trace identifier generated for the specific API query execution. |
| `alexandria[].capability` | The specific capability name executed, here `ownership/insider-transactions`. |
| `alexandria[].error` | Error object populated when the request fails validation or processing. |
| `alexandria[].error.code` | Machine-readable error identifier, such as `missing_option`. |
| `alexandria[].error.message` | Plain text explanation of the validation or operational error. |
| `alexandria[].error.status` | HTTP status code associated with the error response, formatted as an integer. |
| `alexandria[].feedbackRef` | Short diagnostic reference identifier for tracking and reporting request issues. |
| `alexandria[].provider` | Identifier of the data provider fulfilling the request (`fiscal-ai`). |

### Notes

- You must provide at least one entity identifier: `fscl`, `companyKey`, `ticker` (with `exchange`), `cusip`, `isin`, `figi`, or `cik`.
- Results are paginated up to 250 rows per request using `pageNumber` (1-indexed) and `pageSize`.
- Examine the transaction type field on returned transactions before evaluating activity, as routine stock grants and tax withholdings are listed in the same series as open-market trades.
- To review current position totals instead of transaction history, use [fiscal-ai/ownership-insider-holders](/apis/fiscal-ai/ownership-insider-holders).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/ownership-insider-transactions.json`](../../../catalog/models/fiscal-ai/ownership-insider-transactions.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/ownership-insider-transactions
