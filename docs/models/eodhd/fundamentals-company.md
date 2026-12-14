# EODHD Fundamentals Company API: pricing, parameters and code examples

`eodhd/fundamentals-company` · data API · EODHD · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.2 per call · **Modes:** sync

Read company fundamentals for one listed stock, ETF, fund, or index on any of EODHD's 70+ exchanges, not only SEC filers: profile, highlights, valuation, share stats, holders, earnings history and trend, and yearly or…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.2)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eodhd/fundamentals-company", "ticker": "AAPL"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eodhd/fundamentals-company', {'ticker': 'AAPL'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eodhd/fundamentals-company", {
  "ticker": "AAPL"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eodhd/fundamentals-company", sandbase.Params{
	"ticker": "AAPL",
})
```

Same call via the path form: `POST /v1/api/eodhd/fundamentals-company` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `filter` | string |  | One section or field, nested with ::, several comma-separated. Examples: General, Highlights, Valuation, Financials::Balance_Sheet::yearly, General::Code. A single missing field answers the string NA. The cost is 10…  |
| `ticker` | string | yes | One ticker as SYMBOL.EXCHANGE, such as AAPL.US, BP.LSE, SAP.XETRA, EURUSD.FOREX, or BTC-USD.CC. A comma-separated list is not accepted.  |

## Details

Returns fundamental data for a single company, ETF, fund, or index across global exchanges. Requests require an exchange-qualified ticker symbol and can optionally accept a field filter to narrow down the payload. Output sections vary by instrument type and include financial statements, analyst consensus, earnings history, and ESG ratings.

### Use cases

- Retrieve consensus analyst price targets and recommendation breakdowns for an equity.
- Evaluate a company's historical quarterly earnings performance and surprise percentages against estimates.
- Extract historical annual EPS figures to model long-term profitability trends.
- Audit corporate ESG involvement flags across controversial business activities like weapons or tobacco.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eodhd/fundamentals-company" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ticker": "AAPL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ticker` | string | Yes | One ticker as SYMBOL.EXCHANGE, such as AAPL.US, BP.LSE, SAP.XETRA, EURUSD.FOREX, or BTC-USD.CC. A comma-separated list is not accepted. |
| `filter` | string | No | One section or field, nested with ::, several comma-separated. Examples: General, Highlights, Valuation, Financials::Balance_Sheet::yearly, General::Code. A single missing field answers the string NA. The cost is 10 API calls either way. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "AnalystRatings": {
    "Buy": 6,
    "Hold": 12,
    "Rating": 3.8409,
    "Sell": 3,
    "StrongBuy": 20,
    "StrongSell": 3,
    "TargetPrice": 349.411
  },
  "ESGScores": {
    "ActivitiesInvolvement": {
      "0": "...",
      "1": "...",
      "10": "...",
      "11": "...",
      "12": "...",
      "13": "...",
      "14": "...",
      "2": "..."
    },
    "ControversyLevel": 3,
    "Disclaimer": "The ESG data currently in a very early Beta stage and not intended for any production use. It will be removed from the feed on December 31, 2020.",
    "EnvironmentScore": 0.99,
    "EnvironmentScorePercentile": 5,
    "GovernanceScore": 11.18,
    "GovernanceScorePercentile": 5,
    "RatingDate": "2019-01-01"
  },
  "Earnings": {
    "Annual": {
      "1994-09-30": "...",
      "1995-09-30": "...",
      "1996-09-30": "...",
      "1997-09-30": "...",
      "1998-09-30": "...",
      "1999-09-30": "...",
      "2000-09-30": "...",
      "2001-09-30": "..."
    },
    "History": {
      "1993-12-31": "...",
      "1994-03-31": "...",
      "1994-06-30": "...",
      "1994-09-30": "...",
      "1994-12-31": "...",
      "1995-03-31": "...",
      "1995-06-30": "...",
      "1995-09-30": "..."
    },
    "Trend": {
      "Annual": "...",
      "Quarterly": "..."
    }
  },
  "Financials": {
    "Balance_Sheet": {
      "currency_symbol": "USD",
      "quarterly": "...",
      "yearly": "..."
    },
    "Cash_Flow": {
      "currency_symbol": "USD",
      "quarterly": "...",
      "yearly": "..."
    },
    "Income_Statement": {
      "currency_symbol": "USD",
      "quarterly": "...",
      "yearly": "..."
    }
  },
  "General": {
    "Address": "One Apple Park Way, Cupertino, CA, United States, 95014",
    "AddressData": {
      "City": "Cupertino",
      "Country": "United States",
      "State": "CA",
      "Street": "One Apple Park Way",
      "ZIP": "95014"
    },
    "CIK": "0000320193",
    "CUSIP": null,
    "Code": "AAPL",
    "CountryISO": "US",
    "CountryName": "USA",
    "CurrencyCode": "USD"
  },
  "Highlights": {
    "BookValue": 7.713,
    "DilutedEpsTTM": 8.98,
    "DividendShare": 1.06,
    "DividendYield": 0.0031,
    "EBITDA": 171486003200,
    "EPSEstimateCurrentQuarter": 2.9149,
    "EPSEstimateCurrentYear": 8.832,
    "EPSEstimateNextQuarter": 2.8966
  },
  "Holders": {
    "Funds": {
      "0": "...",
      "1": "...",
      "10": "...",
      "11": "...",
      "12": "...",
      "13": "...",
      "14": "...",
      "15": "..."
    },
    "Institutions": {
      "0": "...",
      "1": "...",
      "10": "...",
      "11": "...",
      "12": "...",
      "13": "...",
      "14": "...",
      "15": "..."
    }
  },
  "InsiderTransactions": {
    "0": {
      "date": "2026-12-08",
      "ownerCik": "0001780525",
      "ownerName": "Newstead Jennifer",
      "postTransactionAmount": 18006,
      "secLink": "https://www.sec.gov/Archives/edgar/data/320193/000114036126047716/0001140361-26-047716-index.htm",
      "transactionAcquiredDisposed": "D",
      "transactionAmount": 2398,
      "transactionCode": "S"
    },
    "1": {
      "date": "2026-12-01",
      "ownerCik": "0001780525",
      "ownerName": "Newstead Jennifer",
      "postTransactionAmount": 20404,
      "secLink": "https://www.sec.gov/Archives/edgar/data/320193/000114036126046868/0001140361-26-046868-index.htm",
      "transactionAcquiredDisposed": "D",
      "transactionAmount": 2398,
      "transactionCode": "S"
    },
    "10": {
      "date": "2026-10-27",
      "ownerCik": "0001780525",
      "ownerName": "Newstead Jennifer",
      "postTransactionAmount": 32396,
      "secLink": "https://www.sec.gov/Archives/edgar/data/320193/000114036126041201/0001140361-26-041201-index.htm",
      "transactionAcquiredDisposed": "D",
      "transactionAmount": 2399,
      "transactionCode": "S"
    },
    "11": {
      "date": "2026-10-20",
      "ownerCik": "0001780525",
      "ownerName": "Newstead Jennifer",
      "postTransactionAmount": 34795,
      "secLink": "https://www.sec.gov/Archives/edgar/data/320193/000114036126040540/0001140361-26-040540-index.htm",
      "transactionAcquiredDisposed": "D",
      "transactionAmount": 2399,
      "transactionCode": "S"
    },
    "12": {
      "date": "2026-10-16",
      "ownerCik": "0002050912",
      "ownerName": "Parekh Kevan",
      "postTransactionAmount": 17539,
      "secLink": "https://www.sec.gov/Archives/edgar/data/320193/000114036126040126/0001140361-26-040126-index.htm",
      "transactionAcquiredDisposed": "D",
      "transactionAmount": 40,
      "transactionCode": "S"
    },
    "13": {
      "date": "2026-10-16",
      "ownerCik": "0002050912",
      "ownerName": "Parekh Kevan",
      "postTransactionAmount": 17579,
      "secLink": "https://www.sec.gov/Archives/edgar/data/320193/000114036126040126/0001140361-26-040126-index.htm",
      "transactionAcquiredDisposed": "D",
      "transactionAmount": 80,
      "transactionCode": "S"
    },
    "14": {
      "date": "2026-10-16",
      "ownerCik": "0002050912",
      "ownerName": "Parekh Kevan",
      "postTransactionAmount": 17659,
      "secLink": "https://www.sec.gov/Archives/edgar/data/320193/000114036126040126/0001140361-26-040126-index.htm",
      "transactionAcquiredDisposed": "D",
      "transactionAmount": 880,
      "transactionCode": "S"
    },
    "15": {
      "date": "2026-10-16",
      "ownerCik": "0002050912",
      "ownerName": "Parekh Kevan",
      "postTransactionAmount": 18539,
      "secLink": "https://www.sec.gov/Archives/edgar/data/320193/000114036126040126/0001140361-26-040126-index.htm",
      "transactionAcquiredDisposed": "D",
      "transactionAmount": 192,
      "transactionCode": "S"
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `AnalystRatings.TargetPrice` | Consensus target price calculated from analyst projections, denominated in the reporting currency. |
| `AnalystRatings.Rating` | Normalized overall analyst recommendation score on a numeric scale. |
| `AnalystRatings.StrongBuy` | Count of analysts currently issuing a Strong Buy recommendation. |
| `ESGScores.TotalEsg` | Overall ESG score combining environmental, social, and corporate governance assessments. |
| `ESGScores.ActivitiesInvolvement` | Keyed map of industry categories indicating whether the company has active involvement, marked as 'Yes' or 'No'. |
| `Earnings.Annual` | Dictionary of past fiscal year end dates mapped to the actual EPS achieved for that year. |
| `Earnings.History` | Dictionary of quarterly period end dates containing reported dates, actual EPS, estimates, differences, and surprise percentages. |

### Notes

- Tickers must be formatted as SYMBOL.EXCHANGE (e.g., AAPL.US); comma-separated lists are rejected.
- The filter parameter accepts comma-separated section names and nested fields separated by :: (e.g., Financials::Balance_Sheet::yearly), returning the string 'NA' if a specified field does not exist.
- If you only have an entity or company name, find the correct ticker using [eodhd/symbols-search](/apis/eodhd/symbols-search), and query [eodhd/prices-eod](/apis/eodhd/prices-eod) for historical pricing.
- Data comes from EODHD and is returned as the source publishes it.

### Pricing

$0.2 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eodhd/fundamentals-company.json`](../../../catalog/models/eodhd/fundamentals-company.json) · Store page: https://www.sandbase.ai/model/eodhd/fundamentals-company
