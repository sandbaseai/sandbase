# Fiscal.ai Ownership Insider Transactions API: pricing, parameters and code examples

`fiscal-ai/ownership-insider-transactions` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Call to see insider activity over time.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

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

Returns insider transaction records for a given company, reporting individual trades, grants, and dispositions alongside filing references. Queries accept identifiers such as companyKey, ticker with exchange, CIK, or the stable fscl ID. Responses are paginated and include total counts and page navigation markers.

### Use cases

- Track open-market share sales and purchases by corporate officers and directors over time.
- Distinguish between discretionary market transactions and non-market events like option exercises or tax withholdings.
- Audit individual insider filings by following direct links to primary regulatory filing PDFs.
- Monitor changes in insider share balances after significant corporate events or earnings announcements.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/ownership-insider-transactions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"companyKey": "NASDAQ_AAPL"}'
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
  "data": [
    {
      "acquiredDisposed": "disposed",
      "amendmentMarker": null,
      "countedUnder": null,
      "currency": "USD",
      "disclaimed": false,
      "filingDate": "2026-12-10",
      "holderId": "1ad83b4f-8e2e-4cc2-9850-3b383ec28ca2",
      "holderName": "Jennifer G. Newstead",
      "priceHigh": 350.37,
      "priceLow": 350.37,
      "relationship": [
        "officer"
      ],
      "securityName": "Common Stock",
      "shares": 2398,
      "sharesAfter": 18006,
      "sources": [
        {
          "document": "https://api.fiscal.ai/v1/company/ownership/filing/0001140361-26-047716/pdf?companyKey=NASDAQ_AAPL",
          "filedPrice": null
        }
      ],
      "title": "SVP, GC and Government Affairs",
      "transactionDate": "2026-12-08",
      "transactionType": "Open Market Sale",
      "transactionValue": 840187.26
    }
  ],
  "pagination": {
    "hasNextPage": false,
    "hasPreviousPage": false,
    "page": 1,
    "pageSize": 250,
    "totalCount": 151,
    "totalPages": 1
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].holderName` | Full name of the reporting insider executing the transaction. |
| `data[].relationship` | Array of corporate roles held by the insider, such as officer or director. |
| `data[].title` | Specific corporate job title of the insider at the time of filing. |
| `data[].transactionType` | Classification of the trade event, such as Open Market Sale or option exercise. |
| `data[].transactionDate` | Date the transaction took place, formatted as YYYY-MM-DD. |
| `data[].shares` | Number of shares acquired or disposed of in the transaction. |
| `data[].sharesAfter` | Total number of shares held by the insider immediately following the transaction. |
| `data[].transactionValue` | Total monetary value of the transaction in the specified currency. |
| `data[].sources[].document` | URL link to the source regulatory filing PDF associated with the trade report. |
| `pagination.totalCount` | Total number of transaction records available across all pages for the query. |

### Notes

- When querying with ticker, you must also provide the exchange code to ensure the company is uniquely resolved.
- Transactions are paginated with pageNumber (1-indexed) and pageSize (up to 250 rows per request).
- Inactive insiders are omitted by default; set includeInactive to true to retrieve their historical records.
- For aggregate position summaries rather than individual trade logs, see [fiscal-ai/ownership-insider-holders](/apis/fiscal-ai/ownership-insider-holders).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/ownership-insider-transactions.json`](../../../catalog/models/fiscal-ai/ownership-insider-transactions.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/ownership-insider-transactions
