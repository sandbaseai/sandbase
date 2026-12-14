# Fiscal.ai Fund Letters Company API: pricing, parameters and code examples

`fiscal-ai/fund-letters-company` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Call for the qualitative case on a company as professional investors put it, with the stance and conviction attached.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/fund-letters-company"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/fund-letters-company', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/fund-letters-company", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/fund-letters-company", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/fund-letters-company` with the body above minus `model`.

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

Returns investor sentiment and qualitative investment theses extracted from professional fund letters for a specific company. Requests require a single company identifier, such as the proprietary `fscl` ID, a combined `companyKey` (like `NASDAQ_AAPL`), or standard market codes like `ticker` with `exchange`, `cusip`, `isin`, `figi`, or `cik`. The payload includes coverage statistics, company metadata, and an array of individual fund theses detailing conviction levels, risks, and catalysts.

### Use cases

- Compile bull and bear cases articulated by institutional fund managers during deep-dive equity research.
- Track shifts in hedge fund and asset manager sentiment over time by analyzing historical letter commentary.
- Identify key monitoring points and operational risks highlighted by active fund investors.
- Supplement quantitative valuation models with qualitative peer commentary regarding management and capital allocation.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/fund-letters-company" \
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
  "company": {
    "companyFiscalIdentifier": "FSCLC4VNY8NEQ478",
    "companyKey": "NASDAQ_AAPL",
    "displayNameEnglish": "Apple Inc.",
    "headquartersCountryCode": "US",
    "headquartersCountryName": "United States",
    "industry": "Technology Hardware, Storage & Peripherals",
    "industryGroup": "Technology Hardware & Equipment",
    "marketCapUsd": 4921323434300,
    "primaryListing": {
      "exchangeCode": "NASDAQ",
      "exchangeName": "Nasdaq Stock Market",
      "operatingMic": "XNAS",
      "ticker": "AAPL"
    },
    "sector": "Information Technology",
    "subIndustry": "Technology Hardware, Storage & Peripherals"
  },
  "stats": {
    "firstPeriod": "2020Q1",
    "fundCount": 410,
    "investorCount": 265,
    "latestPeriod": "2026Q4",
    "letterCount": 939
  },
  "theses": [
    {
      "businessQualitySummary": "Seamless ecosystem integration of hardware and software retains customers, supporting strong pricing power and disproportionate industry revenue capture.",
      "capitalAllocationSummary": null,
      "catalystSummary": null,
      "conviction": "medium",
      "decisionRelevantTakeaways": [
        "Services have made Apple a more recurring, higher-margin business, aided by its lucrative Google search licensing agreement."
      ],
      "financialExpectations": null,
      "fund": {
        "fundId": "fscl_fund_3MFE2HBU990",
        "fundName": "Global Equity"
      },
      "investor": {
        "investorId": "fscl_investor_3WVB3MCR343",
        "investorName": "Royal London Asset Management"
      },
      "letter": {
        "letterId": "fscl_document_4AVP9FHF318",
        "reportPeriod": "2026Q4",
        "reportPeriodQuarter": 4,
        "reportPeriodYear": 2026,
        "title": "STOCKS IN MOTION: The fast and the fruitful – Ferrari, Apple and the art of compounding"
      },
      "managementAssessment": null,
      "materialityBasis": [
        "substantive_thesis"
      ],
      "monitoringPoints": [
        "Impact of evolving AI search habits on the Google licensing agreement and App Store economics."
      ],
      "performanceOrActionSummary": null,
      "positionSizeBasis": null,
      "positionSizeDescription": null,
      "positionSizePercent": null,
      "relationship": "long",
      "riskSummary": "Evolving AI search habits could reduce the value of its Google licensing agreement, agentic AI could challenge App Store economics, and rising memory costs p...",
      "sourceQuote": "Apple is a company that has moved through the Corporate Life Cycle several times, but in our view sits in the Compounding stage today. The company has master...",
      "stance": "bullish",
      "thesisSummary": "Apple is a Compounder that has mastered the integration of hardware, custom silicon, and software to create a sticky ecosystem with strong pricing power and ...",
      "timeHorizon": "long_term",
      "valuationSummary": null,
      "variantPerception": null
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `company.companyFiscalIdentifier` | Persistent unique identifier assigned to the company that remains unchanged across renames, ticker updates, or relistings. |
| `stats.letterCount` | Total number of investor letters mentioning this company across the covered period. |
| `stats.firstPeriod` | Earliest reporting quarter available in the letter archive for this company, formatted as four-digit year and quarter (e.g., `2020Q1`). |
| `theses[].fund.fundName` | Name of the specific investment fund or strategy that published the thesis. |
| `theses[].letter.letterId` | Unique identifier for the source letter document containing the commentary. |
| `theses[].stance` | Directional bias of the author toward the company, such as `bullish` or `bearish`. |
| `theses[].conviction` | Assessed level of investor conviction in the position or thesis, such as `medium`. |
| `theses[].thesisSummary` | Condensed overview of the investor's core investment argument regarding the company. |
| `theses[].decisionRelevantTakeaways[]` | List of key actionable insights and strategic takeaways derived from the fund letter's commentary. |
| `theses[].monitoringPoints[]` | List of specific metrics, events, or headwinds the investor tracks to validate or exit the thesis. |

### Notes

- To look up an investor's full archive across all holdings rather than a single company, use [fiscal-ai/fund-letters-investor](/apis/fiscal-ai/fund-letters-investor).
- Identify companies using either `fscl` for stable lookups across corporate actions, `companyKey` formatted as `{EXCHANGE}_{TICKER}`, or standalone identifiers like `ticker` paired with `exchange`.
- Thesis fields like `valuationSummary`, `catalystSummary`, and `timeHorizon` return `null` when the source letter does not explicitly address those topics.
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/fund-letters-company.json`](../../../catalog/models/fiscal-ai/fund-letters-company.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/fund-letters-company
