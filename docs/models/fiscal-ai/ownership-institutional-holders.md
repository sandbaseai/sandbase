# Fiscal.ai Ownership Institutional Holders API: pricing, parameters and code examples

`fiscal-ai/ownership-institutional-holders` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Call to see who institutionally owns a company and who moved last quarter.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/ownership-institutional-holders"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/ownership-institutional-holders', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/ownership-institutional-holders", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/ownership-institutional-holders", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/ownership-institutional-holders` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key. Use when a company has no ticker, or after a rename.  |
| `figi` | string |  | OpenFIGI identifier of the security. Licensed identifier.  |
| `fscl` | string |  | Fiscal.ai's stable company identifier, the `companyFiscalIdentifier` field. The only identifier that survives a ticker change or a relisting, so prefer it when carrying a company between calls.  |
| `isin` | string |  | ISIN of the security. Licensed identifier.  |
| `year` | number |  | Calendar year of the reported quarter. Defaults to the latest reported.  |
| `cusip` | string |  | CUSIP of the security. Licensed identifier.  |
| `ticker` | string |  | Ticker symbol, for example MSFT. Only unique within an exchange, so pass `exchange` with it.  |
| `quarter` | number |  | Quarter, 1 to 4. Pass with `year` to read a historical position rather than the latest.  |
| `exchange` | string |  | Exchange code for `ticker`, for example NASDAQ, or a MIC code for a non-US/CA listing.  |
| `pageSize` | number |  | Rows per page, up to 250. Defaults to 250; page for more.  |
| `companyKey` | string |  | Exchange and ticker joined by an underscore: `NASDAQ_MSFT` for US and Canadian listings, or MIC code and ticker elsewhere, as in `XWAR_PKN`.  |
| `pageNumber` | number |  | Page number, 1-indexed.  |

## Details

Returns institutional ownership data for a company during a specified reporting quarter, reporting one holder per row along with quarter-end report dates and actual SEC filing dates. Requests require at least one company identifier, such as `fscl`, `companyKey`, `ticker`, `cusip`, `isin`, `figi`, or `cik`. If omitted, historical quarters can be queried using `year` and `quarter` parameters.

### Use cases

- Identify which institutional investment managers hold equity in a specific public company.
- Track quarter-over-quarter position shifts and changes in institutional ownership levels.
- Inspect the lag between the quarter-end report date and the actual Form 13F filing date.
- Retrieve historical institutional shareholder breakdowns for past financial quarters.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/ownership-institutional-holders" \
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
| `year` | number | No | Calendar year of the reported quarter. Defaults to the latest reported. |
| `quarter` | number | No | Quarter, 1 to 4. Pass with `year` to read a historical position rather than the latest. |
| `pageNumber` | number | No | Page number, 1-indexed. |
| `pageSize` | number | No | Rows per page, up to 250. Defaults to 250; page for more. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "d1a0249936937b393607e53fd0bdfae566faba3ec2a64d3f9a026b2d6e57ac78",
      "capability": "ownership/institutional-holders",
      "error": {
        "code": "missing_option",
        "message": "ownership/institutional-holders requires one of fscl or companyKey or ticker or cusip or isin or figi or cik.",
        "status": 400
      },
      "feedbackRef": "aaoJAdWInJu",
      "feedbackToken": "v1.WyJkMWEwMjQ5OTM2OTM3YjM5MzYwN2U1M2ZkMGJkZmFlNTY2ZmFiYTNlYzJhNjRkM2Y5YTAyNmIyZDZlNTdhYzc4IiwiZmlzY2FsLWFpIiwib3duZXJzaGlwL2luc3RpdHV0aW9uYWwtaG9sZGVycyIsMT...",
      "provider": "fiscal-ai"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | Array containing response objects or operation statuses for the executed request. |
| `alexandria[].alexandriaId` | Unique execution identifier assigned to the specific query transaction. |
| `alexandria[].capability` | The name of the API capability evaluated, here set to 'ownership/institutional-holders'. |
| `alexandria[].error.code` | Short code identifying the reason for request failure, such as 'missing_option'. |
| `alexandria[].error.message` | Human-readable description explaining the error and any missing required parameters. |
| `alexandria[].error.status` | Standard HTTP error status code representing the outcome of the request. |
| `alexandria[].provider` | Data provider providing the endpoint response, set to 'fiscal-ai'. |

### Notes

- At least one identifier must be provided (`fscl`, `companyKey`, `ticker`, `cusip`, `isin`, `figi`, or `cik`). Passing `ticker` requires also supplying `exchange`.
- Results are paginated up to 250 records per page using `pageNumber` and `pageSize`, and successful responses include a `pagination` block with offset and navigation flags.
- To view holdings grouped by the investor rather than the company, query [fiscal-ai/ownership-holder-holdings](/apis/fiscal-ai/ownership-holder-holdings), or check [fiscal-ai/ownership-insider-holders](/apis/fiscal-ai/ownership-insider-holders) for insider positions.
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/ownership-institutional-holders.json`](../../../catalog/models/fiscal-ai/ownership-institutional-holders.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/ownership-institutional-holders
