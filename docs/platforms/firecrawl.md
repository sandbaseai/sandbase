# Firecrawl API: 19 endpoints with pricing and code examples

Call 19 Firecrawl endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Firecrawl in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Firecrawl%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price |
|---|---|---|
| [`firecrawl/batch/scrape`](../models/firecrawl/batch/scrape.md) | Scrape multiple URLs in a single batch job. Submit a list of URLs and poll for results as each page completes. | $0.0075 per run in this example (actual price may vary) |
| [`firecrawl/crawl`](../models/firecrawl/crawl.md) | Crawl an entire website starting from a URL. Discovers and scrapes all reachable pages, returning clean markdown for each. Runs… | $0.0075 per run in this example (actual price may vary) |
| [`firecrawl/government-search`](../models/firecrawl/government-search.md) | Use first for any US government, legal, tax, court, permit, statute, regulation, grant or procurement question, before web search: what a… | variable (reference: $0.001) |
| [`firecrawl/map`](../models/firecrawl/map.md) | Discovers and returns URLs found across a target website. Provide an HTTPS target address and define the maximum link count to map site… | $0.0075 per call |
| [`firecrawl/maps-directions`](../models/firecrawl/maps-directions.md) | Routes between two addresses, place names, or coordinate pairs. | variable (reference: $0.01) |
| [`firecrawl/maps-rating-trend`](../models/firecrawl/maps-rating-trend.md) | Monthly rating trend for one business from its newest 60 reviews (one request): per calendar month the review count, average rating and… | variable (reference: $0.01) |
| [`firecrawl/maps-reviews`](../models/firecrawl/maps-reviews.md) | Get Maps user reviews, star ratings, and owner responses for any business by feature ID. Retrieve paginated review text with sort and… | variable (reference: $0.02) |
| [`firecrawl/maps-search`](../models/firecrawl/maps-search.md) | Find businesses such as restaurants, cafes, hotels and shops on Maps by free-text query (name and/or 'category in city'). | variable (reference: $0.02) |
| [`firecrawl/research-inspect`](../models/firecrawl/research-inspect.md) | Read a paper's metadata and abstract without retrieving full text. | variable (reference: $0.001) |
| [`firecrawl/research-read`](../models/firecrawl/research-read.md) | Retrieve paper passages relevant to a question. | variable (reference: $0.001) |
| [`firecrawl/research-related`](../models/firecrawl/research-related.md) | Find similar work, papers citing a seed or its references, ranked for your research question. | variable (reference: $0.001) |
| [`firecrawl/research-search`](../models/firecrawl/research-search.md) | Find research papers, studies and preprints about a topic or research question, for a literature review or to cite the evidence, then use… | variable (reference: $0.001) |
| [`firecrawl/scrape`](../models/firecrawl/scrape.md) | Scrapes content from target web pages with automatic handling of JavaScript rendering. Returns extracted page data based on specified… | $0.0075 per call |
| [`firecrawl/search`](../models/firecrawl/search.md) | Searches the web using a text query and returns relevant pages with their titles, descriptions, and source URLs. Supports adjusting result… | $0.015 per call |
| [`firecrawl/trends-interest-by-region`](../models/firecrawl/trends-interest-by-region.md) | Where a term is most popular: top states, countries, metros or cities. | variable (reference: $0.01) |
| [`firecrawl/trends-interest-over-time`](../models/firecrawl/trends-interest-over-time.md) | Trend lines, seasonality, or comparing popularity of terms over a period. | variable (reference: $0.01) |
| [`firecrawl/trends-related-queries`](../models/firecrawl/trends-related-queries.md) | Keyword research: what else people search alongside a term, and what is newly rising. | variable (reference: $0.01) |
| [`firecrawl/trends-suggestions`](../models/firecrawl/trends-suggestions.md) | Disambiguate a term (Apple the company vs the fruit) before comparing interest. | variable (reference: $0.001) |
| [`firecrawl/trends-trending-now`](../models/firecrawl/trends-trending-now.md) | What people are searching for right now in a country; news and breakout topics. | variable (reference: $0.01) |

## Quick start

[Preview `firecrawl/batch/scrape` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=firecrawl%2Fbatch%2Fscrape) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "firecrawl/batch/scrape", "urls": ["https://example.com"]}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
