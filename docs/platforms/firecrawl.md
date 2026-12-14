# Firecrawl API: 14 endpoints with pricing and code examples

Call 14 Firecrawl endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`firecrawl/batch/scrape`](../models/firecrawl/batch/scrape.md) | Scrape multiple URLs in a single batch job. Submit a list of URLs and poll for results as each page completes. | from $0.0075 per run, depending on parameters |
| [`firecrawl/crawl`](../models/firecrawl/crawl.md) | Crawl an entire website starting from a URL. Discovers and scrapes all reachable pages, returning clean markdown for each. Runs… | from $0.0075 per run, depending on parameters |
| [`firecrawl/map`](../models/firecrawl/map.md) | Discovers and returns URLs found across a target website. Provide an HTTPS target address and define the maximum link count to map site… | $0.0075 per call |
| [`firecrawl/maps-directions`](../models/firecrawl/maps-directions.md) | Routes between two addresses, place names, or coordinate pairs. | about $0.01 per call |
| [`firecrawl/maps-rating-trend`](../models/firecrawl/maps-rating-trend.md) | Monthly rating trend for one business from its newest 60 reviews (one request): per calendar month the review count, average rating and… | about $0.01 per call |
| [`firecrawl/maps-reviews`](../models/firecrawl/maps-reviews.md) | Public reviews (e.g. | about $0.02 per call |
| [`firecrawl/maps-search`](../models/firecrawl/maps-search.md) | Find businesses such as restaurants, cafes, hotels and shops on Maps by free-text query (name and/or 'category in city'). | about $0.02 per call |
| [`firecrawl/scrape`](../models/firecrawl/scrape.md) | Scrapes content from target web pages with automatic handling of JavaScript rendering. Returns extracted page data based on specified… | $0.0075 per call |
| [`firecrawl/search`](../models/firecrawl/search.md) | Searches the web using a text query and returns relevant pages with their titles, descriptions, and source URLs. Supports adjusting result… | $0.015 per call |
| [`firecrawl/trends-interest-by-region`](../models/firecrawl/trends-interest-by-region.md) | Where a term is most popular: top states, countries, metros or cities. | about $0.01 per call |
| [`firecrawl/trends-interest-over-time`](../models/firecrawl/trends-interest-over-time.md) | Trend lines, seasonality, or comparing popularity of terms over a period. | about $0.01 per call |
| [`firecrawl/trends-related-queries`](../models/firecrawl/trends-related-queries.md) | Keyword research: what else people search alongside a term, and what is newly rising. | about $0.01 per call |
| [`firecrawl/trends-suggestions`](../models/firecrawl/trends-suggestions.md) | Disambiguate a term (Apple the company vs the fruit) before comparing interest. | about $0.001 per call |
| [`firecrawl/trends-trending-now`](../models/firecrawl/trends-trending-now.md) | What people are searching for right now in a country; news and breakout topics. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "firecrawl/batch/scrape", "urls": ["https://example.com"]}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
