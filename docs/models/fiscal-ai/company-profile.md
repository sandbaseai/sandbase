# Fiscal.ai Company Profile API: pricing, parameters and code examples

`fiscal-ai/company-profile` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.06 per call · **Modes:** sync

Call first when starting from a company name or ticker: it returns every other identifier, so one call here makes the rest of this provider addressable.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.06)`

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

Returns profile information, industry classifications, primary and secondary market listings, and identified peer companies for a single corporate entity. Requests require a company or security identifier such as the vendor-assigned company fiscal identifier, a company key combining exchange and ticker, or standard market codes like CIK, FIGI, or ISIN. This endpoint establishes stable identifiers needed to query the provider's financial and market data endpoints.

### Use cases

- Resolving an initial ticker or exchange symbol into persistent platform identifiers before querying financial statements.
- Mapping a corporation's primary listing to all secondary global listings and international ticker codes.
- Extracting a company's sector, industry group, and executive leadership details for organizational overviews.
- Retrieving a pre-compiled list of peer companies and competitive rationale for comparable company analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/company-profile" \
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

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "availableDatasets": [
    "adjusted_numbers"
  ],
  "chiefExecutiveOfficer": "John Ternus",
  "cik": "320193",
  "companyFiscalIdentifier": "FSCLC4VNY8NEQ478",
  "companyId": 1,
  "companyKey": "NASDAQ_AAPL",
  "companyStatus": "active",
  "companyType": "operating_company",
  "descriptionLong": "Apple Inc. operates globally, providing a broad ecosystem of consumer electronics, software, and services. Its hardware portfolio is anchored by the iPhone, ...",
  "descriptionShort": "Apple Inc. designs, manufactures, and markets smartphones, personal computers, tablets, wearables, and accessories worldwide. The company also offers a growi...",
  "displayNameEnglish": "Apple Inc.",
  "earningsFilingDate": "2026-11-03T13:05:15Z",
  "financialPeriodsAvailable": [
    "annual"
  ],
  "foundingYear": 1976,
  "headquartersCountryCode": "US",
  "headquartersCountryName": "United States",
  "headquartersRegion": "North America",
  "industry": "Technology Hardware, Storage & Peripherals",
  "industryGroup": "Technology Hardware & Equipment",
  "ipoYear": 1980,
  "legalDomicileCountryCode": "US",
  "legalDomicileCountryName": "United States",
  "legalNameEnglish": "Apple Inc.",
  "legalNameNative": null,
  "marketCapUsd": 4921323434300,
  "peers": [
    {
      "cik": "789019",
      "companyFiscalIdentifier": "FSCLC6CGT4DXS597",
      "companyId": 2,
      "companyKey": "NASDAQ_MSFT",
      "companyType": "operating_company",
      "displayNameEnglish": "Microsoft Corporation",
      "headquartersCountryCode": "US",
      "headquartersCountryName": "United States",
      "headquartersRegion": "North America",
      "industry": "Software",
      "industryGroup": "Software & Services",
      "marketCapUsd": 3266857245370,
      "peerMarketSegment": null,
      "peerReasoning": "Microsoft is a mega-cap technology peer that competes directly with Apple in personal computing hardware (Surface vs. Mac) and operating systems (Windows vs....",
      "peerRelationship": "direct_competitor",
      "primaryListing": {
        "exchangeCode": "NASDAQ",
        "exchangeName": "Nasdaq Stock Market",
        "figi": "BBG000BPHFS9",
        "figiComposite": "BBG000BPH459",
        "figiShareClass": "BBG001S5TD05",
        "listingFiscalIdentifier": "FSCLL6DEW7ZTD452",
        "operatingMic": "XNAS",
        "securityFiscalIdentifier": "FSCLS8TBZ3EGU251",
        "ticker": "MSFT"
      },
      "sector": "Information Technology",
      "subIndustry": "Systems Software"
    }
  ],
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
  "secondaryListings": [
    {
      "exchangeCode": "XLON",
      "exchangeCountryCode": "GB",
      "exchangeCountryName": "United Kingdom",
      "exchangeName": "London Stock Exchange",
      "figi": "BBG00JPR0LX8",
      "figiComposite": "BBG00JPR0LW9",
      "figiShareClass": "BBG001S5N8V8",
      "listingFiscalIdentifier": "FSCLL6QJA5ENZ486",
      "operatingMic": "XLON",
      "securityFiscalIdentifier": "FSCLS2ETZ3TCY588",
      "securityType": "common_stock",
      "segmentMic": "XLOM",
      "segmentName": "London Stock Exchange MTF (European Quoting Service)",
      "ticker": "0R2V",
      "tradingCurrency": "USD",
      "tradingStatus": "active"
    }
  ],
  "sector": "Information Technology",
  "subIndustry": "Technology Hardware, Storage & Peripherals",
  "tradeNameEnglish": "Apple",
  "tradeNameNative": null,
  "updatedAt": 1797213729
}
```

### Response fields

| Field | Meaning |
|---|---|
| `companyFiscalIdentifier` | Permanent company-level identifier assigned by the provider that persists across ticker changes and exchange relistings. |
| `companyKey` | Composite exchange code and ticker symbol joined by an underscore, such as NASDAQ_AAPL or MIC-based international equivalents. |
| `cik` | Ten-digit Central Index Key assigned by the U.S. Securities and Exchange Commission, formatted as a string. |
| `marketCapUsd` | Total market capitalization of the company expressed in USD. |
| `primaryListing.operatingMic` | Four-character ISO 10383 Market Identifier Code for the primary exchange where the security trades. |
| `primaryListing.securityFiscalIdentifier` | Vendor-specific unique identifier for the underlying security instrument associated with the primary listing. |
| `secondaryListings[].tradingCurrency` | Three-letter ISO 4217 currency code used for trading on the secondary exchange listing. |
| `peers[].peerReasoning` | Text explanation describing why the referenced company is classified as a direct peer or competitor. |
| `availableDatasets[]` | Array of data collection names available to query for this specific company across related endpoints. |
| `updatedAt` | Unix timestamp in seconds indicating when the company profile record was last updated. |

### Notes

- Use the returned `companyFiscalIdentifier` to ensure stable cross-referencing in endpoints like [fiscal-ai/financials-income-statement](/apis/fiscal-ai/financials-income-statement) and [fiscal-ai/company-shares-outstanding](/apis/fiscal-ai/company-shares-outstanding).
- When querying by `ticker`, provide the `exchange` parameter alongside it to disambiguate identical tickers across different exchanges.
- Non-US and non-Canadian listings use ISO Market Identifier Codes (MIC) within `companyKey` and `exchange` instead of exchange acronyms.
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/company-profile.json`](../../../catalog/models/fiscal-ai/company-profile.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/company-profile
