# Fiscal.ai Prices Splits API: pricing, parameters and code examples

`fiscal-ai/prices-splits` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Call to explain a discontinuity, or to reconcile against a price series from elsewhere that is not split-adjusted.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/prices-splits"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/prices-splits', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/prices-splits", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/prices-splits", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/prices-splits` with the body above minus `model`.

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

This endpoint provides historical stock splits and stock dividend records for a given company. Every request requires at least one valid security identifier, such as `fscl`, `companyKey`, `ticker`, `cusip`, `isin`, `figi`, or `cik`.

### Use cases

- Identify split dates and ratios to explain sudden price discontinuities in raw market data.
- Adjust historical share volume and pricing retrieved from unadjusted third-party feeds.
- Audit past corporate actions to reconcile portfolio holdings and cost basis records.
- Verify whether a specific historical corporate event was classified as a stock dividend or a forward split.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/prices-splits" \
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
      "alexandriaId": "b7640df52ee789f506d9c85d66f3df9669b483322bb40f3a5a32314fa4af6daa",
      "capability": "prices/splits",
      "error": {
        "code": "missing_option",
        "message": "prices/splits requires one of fscl or companyKey or ticker or cusip or isin or figi or cik.",
        "status": 400
      },
      "feedbackRef": "a4R9ct9owSS",
      "feedbackToken": "v1.WyJiNzY0MGRmNTJlZTc4OWY1MDZkOWM4NWQ2NmYzZGY5NjY5YjQ4MzMyMmJiNDBmM2E1YTMyMzE0ZmE0YWY2ZGFhIiwiZmlzY2FsLWFpIiwicHJpY2VzL3NwbGl0cyIsMTc5NzE1MDU3NF0.9YrbgmR88y...",
      "provider": "fiscal-ai"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of response objects containing query execution details or errors. |
| `alexandria[].alexandriaId` | Unique hex-encoded tracking identifier assigned to the query execution. |
| `alexandria[].capability` | The specific API capability executed, returned as `prices/splits`. |
| `alexandria[].error.code` | Machine-readable error identifier string, such as `missing_option`. |
| `alexandria[].error.message` | Human-readable explanation of why the query failed. |
| `alexandria[].error.status` | HTTP status code integer representing the error, such as 400. |
| `alexandria[].provider` | The identifier of the underlying data service, returned as `fiscal-ai`. |
| `creditsCost` | The total number of credits deducted for performing the query. |

### Notes

- You must pass at least one identifier among `fscl`, `companyKey`, `ticker`, `cusip`, `isin`, `figi`, or `cik`. If querying by `ticker`, provide `exchange` to disambiguate the listing.
- Prefer `fscl` when tracking companies across renames, ticker updates, or relistings, as it persists across those events.
- Price series in [fiscal-ai/prices-daily](/apis/fiscal-ai/prices-daily) are already split-adjusted, so this endpoint is primarily intended for unadjusted external datasets.
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/prices-splits.json`](../../../catalog/models/fiscal-ai/prices-splits.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/prices-splits
