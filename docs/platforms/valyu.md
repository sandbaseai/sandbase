# Valyu API: 11 endpoints with pricing and code examples

Call 11 Valyu endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`valyu/clinical-trials-search`](../models/valyu/clinical-trials-search.md) | Find clinical study registrations with their protocols, status, and outcomes in natural language. | variable (reference: $0.1) |
| [`valyu/crypto-search`](../models/valyu/crypto-search.md) | Find cryptocurrency price and market data in natural language. | variable (reference: $0.12) |
| [`valyu/economic-indicators-search`](../models/valyu/economic-indicators-search.md) | Find US Bureau of Labor Statistics series and World Bank indicators in natural language. | variable (reference: $0.1) |
| [`valyu/filings-search`](../models/valyu/filings-search.md) | Search the text of US SEC filings (10-K, 10-Q, 8-K and others) in natural language and read the matching passages with links. | variable (reference: $0.17) |
| [`valyu/forex-search`](../models/valyu/forex-search.md) | Find currency-pair exchange rates and their history in natural language. | variable (reference: $0.12) |
| [`valyu/health-references-search`](../models/valyu/health-references-search.md) | Find FDA drug labels and WHO Global Health Observatory statistics in natural language. | variable (reference: $0.06) |
| [`valyu/insider-trades-search`](../models/valyu/insider-trades-search.md) | Find reported insider transactions at US-listed companies in natural language. | variable (reference: $0.17) |
| [`valyu/market-movers-search`](../models/valyu/market-movers-search.md) | Find commodity prices and the day's top US stock gainers, losers, and most active names in natural language. | variable (reference: $0.17) |
| [`valyu/papers-search`](../models/valyu/papers-search.md) | Search the text of arXiv, PubMed, medRxiv, bioRxiv, and ChemRxiv papers in natural language and read the matching passages. | variable (reference: $0.1) |
| [`valyu/prediction-markets-search`](../models/valyu/prediction-markets-search.md) | Find Polymarket and Kalshi events with their current prices in natural language. | variable (reference: $0.1) |
| [`valyu/stocks-search`](../models/valyu/stocks-search.md) | Find stock price data for companies on global exchanges in natural language. | variable (reference: $0.12) |

## Quick start

[Preview `valyu/clinical-trials-search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=valyu%2Fclinical-trials-search) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "valyu/clinical-trials-search", "query": "Clinical trials for semaglutide in type 2 diabetes"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
