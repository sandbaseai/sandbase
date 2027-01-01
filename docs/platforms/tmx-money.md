# TMX Money API: 12 endpoints with pricing and code examples

Call 12 TMX Money endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`money-tmx/company-news`](../models/money-tmx/company-news.md) | You need the recent announcements of a TSX/TSXV company or the id of an article to read in full. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=money-tmx%2Fcompany-news#inspect) |
| [`money-tmx/company-profile`](../models/money-tmx/company-profile.md) | You have a symbol (from `search_symbols` or a money.tmx.com quote URL) and need the company's profile and key data. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=money-tmx%2Fcompany-profile#inspect) |
| [`money-tmx/dividends`](../models/money-tmx/dividends.md) | You need the dividend record of a TSX/TSXV stock or ETF. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=money-tmx%2Fdividends#inspect) |
| [`money-tmx/earnings-calendar`](../models/money-tmx/earnings-calendar.md) | You need which Canadian companies report earnings on a date and how they did against estimates. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=money-tmx%2Fearnings-calendar#inspect) |
| [`money-tmx/filings`](../models/money-tmx/filings.md) | You need financial statements, MD&A, proxy circulars, AIFs, material change reports or news-release filings of a TSX/TSXV issuer. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=money-tmx%2Ffilings#inspect) |
| [`money-tmx/index-constituents`](../models/money-tmx/index-constituents.md) | You need the members and weights of ^TSX (S&P/TSX Composite), ^TX60 (S&P/TSX 60) or another TMX index. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=money-tmx%2Findex-constituents#inspect) |
| [`money-tmx/insider-transactions`](../models/money-tmx/insider-transactions.md) | You need who the insiders (directors, officers, major holders) of a TSX/TSXV company are and what they traded. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=money-tmx%2Finsider-transactions#inspect) |
| [`money-tmx/market-movers`](../models/money-tmx/market-movers.md) | You want today's most traded TSX stocks. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=money-tmx%2Fmarket-movers#inspect) |
| [`money-tmx/news-article`](../models/money-tmx/news-article.md) | You have a `news_id` from `company_news` and need the article text. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=money-tmx%2Fnews-article#inspect) |
| [`money-tmx/price-history`](../models/money-tmx/price-history.md) | You need historical daily prices for a TSX/TSXV symbol. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=money-tmx%2Fprice-history#inspect) |
| [`money-tmx/quotes`](../models/money-tmx/quotes.md) | You need current prices for several TSX/TSXV/US symbols or an index level. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=money-tmx%2Fquotes#inspect) |
| [`money-tmx/search-symbols`](../models/money-tmx/search-symbols.md) | First step: resolve a company name to the `symbol` the other functions take. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=money-tmx%2Fsearch-symbols#inspect) |

## Quick start

[Preview `money-tmx/company-news` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=money-tmx%2Fcompany-news) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "money-tmx/company-news", "symbol": "SHOP"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
