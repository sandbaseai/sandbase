# Fiscal.ai Ownership Insider Holders API: pricing, parameters and code examples

`fiscal-ai/ownership-insider-holders` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Call for the current standing position of officers and directors, including holdings held through trusts and other vehicles.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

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

Returns current equity ownership positions for company officers and directors, itemized by direct and indirect holdings. Requests require a company identifier, such as `fscl`, `companyKey`, or a `ticker` and `exchange` pair. Use this endpoint to inspect standing insider share counts and portfolio values rather than historical trade activity.

### Use cases

- Audit current total equity ownership and voting power for executive leadership teams.
- Inspect indirect insider holdings distributed across family trusts, spouses, or corporate entities.
- Link reported insider holdings directly to their underlying regulatory filing PDFs.
- Screen for governance risks by measuring insider ownership as a percentage of total shares outstanding.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/ownership-insider-holders" \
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
      "cik": "1214128",
      "currency": "USD",
      "holderId": "9522e64c-77df-4df6-8ff2-0cfae7844e89",
      "holderName": "Arthur D. Levinson",
      "holdings": [
        {
          "countedUnder": null,
          "derivativeKind": null,
          "filingDate": "2026-11-16",
          "isCountedInTotal": true,
          "ownershipType": "direct",
          "ownershipVehicle": null,
          "percentOfSharesOutstanding": 0.024494435866547776,
          "securityName": "Common Stock",
          "securityType": "common",
          "sharesHeld": 3559576,
          "sources": [
            {
              "document": "https://api.fiscal.ai/v1/company/ownership/filing/0001140361-26-044773/pdf?companyKey=NASDAQ_AAPL",
              "filedShares": 3559576,
              "pageNumber": null
            }
          ],
          "value": 1210540606.08
        }
      ],
      "isActive": true,
      "percentOfSharesOutstanding": 0.024879787495091926,
      "relationship": [
        "director"
      ],
      "sharesHeldTotal": 3615576,
      "title": "Director",
      "valueTotal": 1229585086.08
    }
  ],
  "pagination": {
    "hasNextPage": false,
    "hasPreviousPage": false,
    "page": 1,
    "pageSize": 250,
    "totalCount": 18,
    "totalPages": 1
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].holderName` | Full legal name of the reporting insider. |
| `data[].relationship[]` | Roles held by the insider at the company, such as 'director' or 'officer'. |
| `data[].sharesHeldTotal` | Sum of all shares held across direct and indirect holdings. |
| `data[].percentOfSharesOutstanding` | Combined share ownership expressed as a percentage of total shares outstanding. |
| `data[].holdings[].ownershipType` | Classification of ownership, designated as either 'direct' or 'indirect'. |
| `data[].holdings[].ownershipVehicle` | Name or description of the holding entity or vehicle, such as a family trust or spouse, when ownership is indirect. |
| `data[].holdings[].sources[].document` | URL pointing to the regulatory filing PDF documenting the reported position. |
| `pagination.totalPages` | Total count of available result pages based on the selected `pageSize`. |

### Notes

- To track past buying and selling activity rather than current static holdings, query [fiscal-ai/ownership-insider-transactions](/apis/fiscal-ai/ownership-insider-transactions).
- Company identification supports multiple standards; use `fscl` to track companies across renames and ticker migrations, or `companyKey` (format: `EXCHANGE_TICKER`) for exchange-specific lookups.
- Results are paginated up to 250 records per page; increment `pageNumber` while `pagination.hasNextPage` is true.
- Inactive holders are excluded by default and can be included by passing `includeInactive: true`.
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/ownership-insider-holders.json`](../../../catalog/models/fiscal-ai/ownership-insider-holders.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/ownership-insider-holders
