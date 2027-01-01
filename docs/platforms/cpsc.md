# CPSC API: 7 endpoints with pricing and code examples

Call 7 CPSC endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`cpsc/get-news-release`](../models/cpsc/get-news-release.md) | Read a release behind a url from list_news_releases or search_site, or a pasted cpsc.gov/Newsroom/News-Releases/... | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cpsc%2Fget-news-release#inspect) |
| [`cpsc/get-recall`](../models/cpsc/get-recall.md) | Read the full notice behind a url from list_recalls, latest_recalls or search_site, or a pasted cpsc.gov/Recalls/... | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cpsc%2Fget-recall#inspect) |
| [`cpsc/latest-recalls`](../models/cpsc/latest-recalls.md) | Check which recalls were announced most recently without filters. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cpsc%2Flatest-recalls#inspect) |
| [`cpsc/list-news-releases`](../models/cpsc/list-news-releases.md) | Find CPSC press releases, safety alerts, civil penalties and enforcement actions; pass a row's url to get_news_release. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cpsc%2Flist-news-releases#inspect) |
| [`cpsc/list-recalls`](../models/cpsc/list-recalls.md) | Browse or filter recalls by hazard or product category (ids from recall_filter_options), keyword or date window; pass each row's url to… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cpsc%2Flist-recalls#inspect) |
| [`cpsc/recall-filter-options`](../models/cpsc/recall-filter-options.md) | Resolve a hazard such as Burn or a product category such as Air Fryer to the taxonomy id list_recalls filters on. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cpsc%2Frecall-filter-options#inspect) |
| [`cpsc/search-site`](../models/cpsc/search-site.md) | Full-text search across recall notices and other cpsc.gov content when the recall listing filters are not enough. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cpsc%2Fsearch-site#inspect) |

## Quick start

[Preview `cpsc/get-news-release` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=cpsc%2Fget-news-release) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cpsc/get-news-release", "url": "https://www.cpsc.gov/Newsroom/News-Releases/2027/Wrap-Up-the-Holidays-with-Safety-CPSC-Offers-Shopping-Tips-for-the-Season"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
