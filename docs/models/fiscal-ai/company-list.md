# Fiscal.ai Company List API: pricing, parameters and code examples

`fiscal-ai/company-list` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.001 per call · **Modes:** sync

Call to discover what is covered, or to resolve names to identifiers when you do not already have a ticker.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/company-list"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/company-list', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/company-list", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/company-list", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/company-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `compact` | boolean |  | Return a slimmer row: fewer descriptors per company, for when the list is only being used to resolve identifiers.  |
| `pageNumber` | number |  | Page number, 1-indexed.  |

## Details

Returns a paginated master list of tracked companies, including their legal names, internal identifiers, ticker symbols, classification metadata, and supported datasets. It accepts optional request parameters for page number and a compact mode toggle.

### Use cases

- Discover the full coverage universe of companies tracked across the platform.
- Resolve company names or SEC CIK numbers to tickers and proprietary platform identifiers.
- Inspect the available datasets per company before making calls to deeper endpoint families.
- Synchronize and map internal security master tables using FIGI identifiers and exchange MICs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/company-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `pageNumber` | number | No | Page number, 1-indexed. |
| `compact` | boolean | No | Return a slimmer row: fewer descriptors per company, for when the list is only being used to resolve identifiers. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "availableDatasets": [
        "adjusted_numbers"
      ],
      "cik": "320193",
      "companyFiscalIdentifier": "FSCLC4VNY8NEQ478",
      "companyId": 1,
      "companyKey": "NASDAQ_AAPL",
      "companyStatus": "active",
      "companyType": "operating_company",
      "displayNameEnglish": "Apple Inc.",
      "earningsFilingDate": "2026-11-03T13:05:15Z",
      "headquartersCountryCode": "US",
      "headquartersCountryName": "United States",
      "headquartersRegion": "North America",
      "industry": "Technology Hardware, Storage & Peripherals",
      "industryGroup": "Technology Hardware & Equipment",
      "legalDomicileCountryCode": "US",
      "legalDomicileCountryName": "United States",
      "legalNameEnglish": "Apple Inc.",
      "legalNameNative": null,
      "marketCapUsd": 4921323434300,
      "primaryListing": {
        "exchangeCode": "NASDAQ",
        "exchangeCountryCode": "US",
        "exchangeCountryName": "United States",
        "exchangeName": "Nasdaq Stock Market",
        "figi": "BBG000B9Y5X2",
        "figiComposite": "BBG000B9XRY4",
        "figiShareClass": "BBG001S5N8V8",
        "listingFiscalIdentifier": "FSCLL2EQZ5FXT551",
        "operatingMic": "XNAS",
        "securityFiscalIdentifier": "FSCLS2ETZ3TCY588",
        "securityType": "common_stock",
        "segmentMic": "XNGS",
        "segmentName": "Nasdaq Global Select Market",
        "ticker": "AAPL",
        "tradingCurrency": "USD",
        "tradingStatus": "active"
      },
      "reportingCurrency": "USD",
      "reportingTemplate": "Standard",
      "sector": "Information Technology",
      "subIndustry": "Technology Hardware, Storage & Peripherals",
      "tradeNameEnglish": "Apple",
      "tradeNameNative": null,
      "updatedAt": 1797127325
    }
  ],
  "pagination": {
    "hasNextPage": true,
    "hasPreviousPage": false,
    "page": 1,
    "pageSize": 1000,
    "totalCount": 13368,
    "totalPages": 14
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].companyId` | Numeric platform-assigned unique identifier for the company. |
| `data[].companyKey` | Composite identifier string consisting of primary exchange code and ticker symbol. |
| `data[].cik` | The Central Index Key assigned to the entity by the U.S. Securities and Exchange Commission. |
| `data[].availableDatasets` | List of feature modules and data collections available for the company. |
| `data[].primaryListing.ticker` | Stock ticker symbol for the company's primary equity listing. |
| `data[].primaryListing.figi` | Financial Instrument Global Identifier for the specific primary listing share class. |
| `data[].marketCapUsd` | Total market capitalization of the company expressed in USD. |
| `data[].earningsFilingDate` | Timestamp of the company's earnings filing in ISO 8601 UTC format. |
| `pagination.page` | Current 1-indexed page number returned in the response. |
| `pagination.totalPages` | Total number of available pages based on current page size. |

### Notes

- Requests support 1-indexed pagination via `pageNumber`, with response metadata detailing `totalCount`, `totalPages`, `hasNextPage`, and `hasPreviousPage`.
- Setting `compact` to `true` strips descriptive profile attributes to reduce payload size when only identifier resolution is required.
- After resolving a company identifier or key, retrieve detailed descriptive attributes using [fiscal-ai/company-profile](/apis/fiscal-ai/company-profile).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/company-list.json`](../../../catalog/models/fiscal-ai/company-list.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/company-list
