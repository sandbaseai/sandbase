# Fiscal.ai Ownership Insider Holders API: pricing, parameters and code examples

`fiscal-ai/ownership-insider-holders` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Call for the current standing position of officers and directors, including holdings held through trusts and other vehicles.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/ownership-insider-holders"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/ownership-insider-holders', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/ownership-insider-holders", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/ownership-insider-holders", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/ownership-insider-holders` with the body above minus `model`.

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

Returns current insider ownership positions for a company, with one row per officer, director, or affiliated entity, including positions held via trusts. Requests require at least one company identifier, such as `fscl`, `companyKey`, `ticker`, `cik`, `isin`, `cusip`, or `figi`. Results are paginated and return up to 250 records per page.

### Use cases

- Audit total equity and indirect holdings owned by corporate officers and board members.
- Assess insider alignment and ownership concentration ahead of an investment decision.
- Verify indirect beneficial ownership held through family trusts or holding companies.
- Track executive departures and dormant positions by filtering on inactive insider records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/ownership-insider-holders" \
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
      "alexandriaId": "dbc64350dd56ba94b4b75a1b17857ef39a4df29e7fccfb3daff13dc48d07a2b3",
      "capability": "ownership/insider-holders",
      "error": {
        "code": "missing_option",
        "message": "ownership/insider-holders requires one of fscl or companyKey or ticker or cusip or isin or figi or cik.",
        "status": 400
      },
      "feedbackRef": "aRdRgFDJfVR",
      "feedbackToken": "v1.WyJkYmM2NDM1MGRkNTZiYTk0YjRiNzVhMWIxNzg1N2VmMzlhNGRmMjllN2ZjY2ZiM2RhZmYxM2RjNDhkMDdhMmIzIiwiZmlzY2FsLWFpIiwib3duZXJzaGlwL2luc2lkZXItaG9sZGVycyIsMTc5NzE1MD...",
      "provider": "fiscal-ai"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of provider responses and operational payloads for the insider holders query. |
| `alexandria[].alexandriaId` | Unique hex-encoded string identifying the execution trace for the request. |
| `alexandria[].capability` | The endpoint action executed, returned here as `ownership/insider-holders`. |
| `alexandria[].provider` | Source namespace providing the ownership data, set to `fiscal-ai`. |
| `alexandria[].error.code` | Machine-readable error identifier returned when a request is invalid, such as `missing_option`. |
| `alexandria[].error.message` | Human-readable explanation describing why the request failed and which required identifiers were missing. |
| `alexandria[].error.status` | HTTP status code representing the error state, such as 400 for bad requests. |
| `alexandria[].feedbackRef` | Alphanumeric tracking reference used for support and diagnostics. |
| `alexandria[].feedbackToken` | Cryptographic authentication token tied to the specific request and feedback session. |

### Notes

- You must pass at least one valid company identifier (`fscl`, `companyKey`, `ticker`, `cik`, `isin`, `cusip`, or `figi`); if you supply `ticker`, you must also supply `exchange`.
- Results support pagination via `pageNumber` (1-indexed) and `pageSize` (defaults to and caps at 250 rows).
- Inactive holders are hidden by default; pass `includeInactive: true` to include them in the results.
- To view historical buy and sell trades rather than current standing balances, use [fiscal-ai/ownership-insider-transactions](/apis/fiscal-ai/ownership-insider-transactions).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/ownership-insider-holders.json`](../../../catalog/models/fiscal-ai/ownership-insider-holders.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/ownership-insider-holders
