# TED API: 2 endpoints with pricing and code examples

Call 2 TED endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ted-europa-eu/get-notice`](../models/ted-europa-eu/get-notice.md) | After search_notices, or when a user gives a TED publication number or pastes a ted.europa.eu/…/notice/… link. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ted-europa-eu%2Fget-notice#inspect) |
| [`ted-europa-eu/search-notices`](../models/ted-europa-eu/search-notices.md) | Find EU public tenders, awards or prior information notices by country, sector (CPV), keyword or date; take a `publication_number` into… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ted-europa-eu%2Fsearch-notices#inspect) |

## Quick start

[Preview `ted-europa-eu/get-notice` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ted-europa-eu%2Fget-notice) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ted-europa-eu/get-notice", "publication_number": "674225-2026"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
