# Fiscal.ai Prices Daily API: pricing, parameters and code examples

`fiscal-ai/prices-daily` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.002 per call · **Modes:** sync

Call for a daily close series.

## Pricing

- **$0.002 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/prices-daily"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/prices-daily', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/prices-daily", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/prices-daily", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/prices-daily` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key. Use when a company has no ticker, or after a rename.  |
| `figi` | string |  | OpenFIGI identifier of the security. Licensed identifier.  |
| `fscl` | string |  | Fiscal.ai's stable company identifier, the `companyFiscalIdentifier` field. The only identifier that survives a ticker change or a relisting, so prefer it when carrying a company between calls.  |
| `isin` | string |  | ISIN of the security. Licensed identifier.  |
| `cusip` | string |  | CUSIP of the security. Licensed identifier.  |
| `latest` | boolean |  | Return only the most recent bar, ignoring the date window.  |
| `ticker` | string |  | Ticker symbol, for example MSFT. Only unique within an exchange, so pass `exchange` with it.  |
| `endDate` | string |  | Inclusive end date, ISO 8601.  |
| `exchange` | string |  | Exchange code for `ticker`, for example NASDAQ, or a MIC code for a non-US/CA listing.  |
| `startDate` | string |  | Inclusive start date, ISO 8601.  |
| `companyKey` | string |  | Exchange and ticker joined by an underscore: `NASDAQ_MSFT` for US and Canadian listings, or MIC code and ticker elsewhere, as in `XWAR_PKN`.  |

## Details

Returns split-adjusted daily price bars for a specific security listing, ordered most recent first. Requests require at least one identifier such as fscl, companyKey, ticker, CUSIP, ISIN, FIGI, or CIK, and optionally accept a date range or latest flag. Results are tied directly to the specified listing rather than aggregated across multiple exchanges.

### Use cases

- Plotting historical split-adjusted closing price charts for a specific exchange listing.
- Fetching the single most recent daily close bar for portfolio valuation by setting latest to true.
- Backtesting equity trading strategies against daily high, low, and close time series.
- Tracking multi-year stock performance across an inclusive ISO 8601 date window.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/prices-daily" \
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
| `startDate` | string | No | Inclusive start date, ISO 8601. |
| `endDate` | string | No | Inclusive end date, ISO 8601. |
| `latest` | boolean | No | Return only the most recent bar, ignoring the date window. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "7949b57413d7e3613b095f3e9c884ab853baf4d9e8f9c5aa7e51652b3365b2d5",
      "capability": "prices/daily",
      "error": {
        "code": "missing_option",
        "message": "prices/daily requires one of fscl or companyKey or ticker or cusip or isin or figi or cik.",
        "status": 400
      },
      "feedbackRef": "ai8IjEAaFQF",
      "feedbackToken": "v1.WyI3OTQ5YjU3NDEzZDdlMzYxM2IwOTVmM2U5Yzg4NGFiODUzYmFmNGQ5ZThmOWM1YWE3ZTUxNjUyYjMzNjViMmQ1IiwiZmlzY2FsLWFpIiwicHJpY2VzL2RhaWx5IiwxNzk3MTUwNTcyXQ.tX8Q-Q55SV9...",
      "provider": "fiscal-ai"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing the query execution results or error details for the requested listing. |
| `alexandria[].alexandriaId` | Unique hex-encoded string identifier generated for this specific API request. |
| `alexandria[].capability` | The specific capability name invoked for the query, such as prices/daily. |
| `alexandria[].error.code` | Machine-readable error code string indicating why the request could not be processed. |
| `alexandria[].error.message` | Human-readable description explaining the missing parameters or failure reason. |
| `alexandria[].error.status` | HTTP status code integer associated with the response error. |
| `alexandria[].feedbackRef` | Short tracking reference code used for support and tracing. |
| `alexandria[].feedbackToken` | Cryptographic feedback token encoding query execution context. |
| `alexandria[].provider` | Name of the upstream data provider handling the endpoint. |
| `creditsCost` | Number of billing credits consumed by executing this query. |

### Notes

- Requests must include at least one valid identifier: fscl, companyKey, ticker (with exchange), cusip, isin, figi, or cik.
- Prices are already split-adjusted; for raw corporate actions or unadjusted data, inspect [fiscal-ai/prices-splits](/apis/fiscal-ai/prices-splits).
- Filter the historical series by supplying inclusive ISO 8601 strings in startDate and endDate, or set latest to true to return only the most recent bar.
- For minute-by-minute pricing throughout the active market session, use [fiscal-ai/prices-intraday](/apis/fiscal-ai/prices-intraday).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/prices-daily.json`](../../../catalog/models/fiscal-ai/prices-daily.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/prices-daily
