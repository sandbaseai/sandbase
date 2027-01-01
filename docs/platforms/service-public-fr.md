# Service-Public.fr API: 4 endpoints with pricing and code examples

Call 4 Service-Public.fr endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`service-public-gouv-fr/get-guide`](../models/service-public-gouv-fr/get-guide.md) | Extracting the title, verification date, breadcrumbs, full procedure text, online service links, and legal references from a… | variable (reference: $0.004) |
| [`service-public-gouv-fr/list-news`](../models/service-public-gouv-fr/list-news.md) | Monitoring recent French government policy announcements, benefit dates, tax updates, and administrative rule changes. | variable (reference: $0.002) |
| [`service-public-gouv-fr/search-directory`](../models/service-public-gouv-fr/search-directory.md) | Looking up contact details, addresses, phone numbers, websites, and SIRET identifiers of French public offices (mairies, prefectures,… | variable (reference: $0.002) |
| [`service-public-gouv-fr/search-procedures`](../models/service-public-gouv-fr/search-procedures.md) | Finding official French government procedures, online forms, simulators, or démarches en ligne by keyword. | variable (reference: $0.002) |

## Quick start

[Preview `service-public-gouv-fr/get-guide` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=service-public-gouv-fr%2Fget-guide) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "service-public-gouv-fr/get-guide", "id": "F14929"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
