# Yahoo Finance API: 13 endpoints with pricing and code examples

Call 13 Yahoo Finance endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`yahoo-finance/analyst`](../models/yahoo-finance/analyst.md) | Get consensus analyst recommendations and recent rating changes for a specific stock ticker symbol. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=yahoo-finance%2Fanalyst#inspect) |
| [`yahoo-finance/closing-price`](../models/yahoo-finance/closing-price.md) | Get a stock or ETF's latest price and previous closing price from Yahoo Finance by ticker symbol, with day high/low, change, volume, and… | [variable (reference: $0.00099)](https://sandbaseai.github.io/cli/?model=yahoo-finance%2Fclosing-price#inspect) |
| [`yahoo-finance/company-profile`](../models/yahoo-finance/company-profile.md) | Obtain a detailed company profile including business summary, key executives, sector, industry, and financial metrics such as revenue,… | [$0.05 per call](https://sandbaseai.github.io/cli/?model=yahoo-finance%2Fcompany-profile#inspect) |
| [`yahoo-finance/earnings`](../models/yahoo-finance/earnings.md) | Get upcoming earnings announcement dates, analyst coverage counts, and historical quarterly EPS data for a US-listed ticker. | [$0.012 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=yahoo-finance%2Fearnings#inspect) |
| [`yahoo-finance/financials`](../models/yahoo-finance/financials.md) | Retrieve comprehensive balance sheet and cash flow statements for a specified ticker symbol. The endpoint returns reporting periods… | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=yahoo-finance%2Ffinancials#inspect) |
| [`yahoo-finance/historical-data`](../models/yahoo-finance/historical-data.md) | Extract historical OHLCV price data for a single ticker over a configurable date range and interval. Returns timestamped records suitable… | [$0.05 per call](https://sandbaseai.github.io/cli/?model=yahoo-finance%2Fhistorical-data#inspect) |
| [`yahoo-finance/institutional-holdings`](../models/yahoo-finance/institutional-holdings.md) | Get institutional ownership metrics, position changes, and top institutional holders for a US-listed stock ticker. | [$0.012 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=yahoo-finance%2Finstitutional-holdings#inspect) |
| [`yahoo-finance/options`](../models/yahoo-finance/options.md) | Fetch options chain data, including call and put contracts, strike prices, and expiration dates, for a specified stock ticker. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=yahoo-finance%2Foptions#inspect) |
| [`yahoo-finance/quote`](../models/yahoo-finance/quote.md) | Look up a stock or ETF by ticker symbol and get its Yahoo Finance quote (price, market cap, volume, and key stats) as normalized JSON. | [variable (reference: $0.00099)](https://sandbaseai.github.io/cli/?model=yahoo-finance%2Fquote#inspect) |
| [`yahoo-finance/search-tickers`](../models/yahoo-finance/search-tickers.md) | Search for stock tickers and companies by name or keyword. Returns matching equities, ETFs, and other instruments across global exchanges… | [$0.05 per call](https://sandbaseai.github.io/cli/?model=yahoo-finance%2Fsearch-tickers#inspect) |
| [`yahoo-finance/statistics`](../models/yahoo-finance/statistics.md) | Look up key financial statistics, valuation metrics, and share information for a single US-listed stock ticker. | [$0.012 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=yahoo-finance%2Fstatistics#inspect) |
| [`yahoo-finance/stock-news`](../models/yahoo-finance/stock-news.md) | Gather the latest financial news articles related to a specified stock ticker. Returns headlines, publishers, links, publish timestamps,… | [$0.05 per call](https://sandbaseai.github.io/cli/?model=yahoo-finance%2Fstock-news#inspect) |
| [`yahoo-finance/trending`](../models/yahoo-finance/trending.md) | List trending financial assets from Yahoo Finance using curated screener categories like top gainers, most active stocks,… | [$0.002084–$0.04168 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=yahoo-finance%2Ftrending#inspect) |

## Quick start

[Preview `yahoo-finance/analyst` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=yahoo-finance%2Fanalyst) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "yahoo-finance/analyst", "keyword": "AAPL"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
