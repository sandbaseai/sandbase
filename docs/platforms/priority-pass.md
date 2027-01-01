# Priority Pass API: 7 endpoints with pricing and code examples

Call 7 Priority Pass endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`prioritypass/get-airport-guide`](../models/prioritypass/get-airport-guide.md) | Terminal-level guidance for an airport that has a Priority Pass guide. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=prioritypass%2Fget-airport-guide#inspect) |
| [`prioritypass/get-article`](../models/prioritypass/get-article.md) | Read a press release or blog post found through list_articles. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=prioritypass%2Fget-article#inspect) |
| [`prioritypass/get-lounge`](../models/prioritypass/get-lounge.md) | Full detail for a lounge or restaurant from list_airport_lounges. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=prioritypass%2Fget-lounge#inspect) |
| [`prioritypass/list-airport-lounges`](../models/prioritypass/list-airport-lounges.md) | List the lounges and restaurants at an airport; feed lounge_slug into get_lounge. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=prioritypass%2Flist-airport-lounges#inspect) |
| [`prioritypass/list-articles`](../models/prioritypass/list-articles.md) | Discover Priority Pass announcements and launches; feed slug into get_article. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=prioritypass%2Flist-articles#inspect) |
| [`prioritypass/list-country-airports`](../models/prioritypass/list-country-airports.md) | Enumerate the airports of a country before listing lounges per airport. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=prioritypass%2Flist-country-airports#inspect) |
| [`prioritypass/search-airports`](../models/prioritypass/search-airports.md) | Turn an airport or city name into country_slug and airport_slug before listing lounges. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=prioritypass%2Fsearch-airports#inspect) |

## Quick start

[Preview `prioritypass/get-airport-guide` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=prioritypass%2Fget-airport-guide) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "prioritypass/get-airport-guide", "slug": "london-heathrow"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
