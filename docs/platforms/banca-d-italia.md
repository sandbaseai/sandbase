# Banca d'Italia API: 5 endpoints with pricing and code examples

Call 5 Banca d'Italia endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bancaditalia-it/exchange-rate-history`](../models/bancaditalia-it/exchange-rate-history.md) | To retrieve historical daily EUR or USD exchange rates for a specific currency over a date range. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bancaditalia-it%2Fexchange-rate-history#inspect) |
| [`bancaditalia-it/latest-exchange-rates`](../models/bancaditalia-it/latest-exchange-rates.md) | To retrieve current official Euro/USD exchange rates published by the Bank of Italy for all 172 tracked currencies or a specific currency. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bancaditalia-it%2Flatest-exchange-rates#inspect) |
| [`bancaditalia-it/list-currencies`](../models/bancaditalia-it/list-currencies.md) | To discover valid ISO currency codes supported by Banca d'Italia FX endpoints or check currency validity periods. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bancaditalia-it%2Flist-currencies#inspect) |
| [`bancaditalia-it/list-news`](../models/bancaditalia-it/list-news.md) | To monitor recent Banca d'Italia announcements, statistical releases, speeches, and regulatory publications, or find article URLs to read… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bancaditalia-it%2Flist-news#inspect) |
| [`bancaditalia-it/read-article`](../models/bancaditalia-it/read-article.md) | To read the full text and download links of a Banca d'Italia news article or publication page returned by list_news or pasted directly. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bancaditalia-it%2Fread-article#inspect) |

## Quick start

[Preview `bancaditalia-it/exchange-rate-history` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bancaditalia-it%2Fexchange-rate-history) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bancaditalia-it/exchange-rate-history", "currency": "USD", "end_date": "2026-11-06", "start_date": "2026-11-02"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
