# BODACC API: 4 endpoints with pricing and code examples

Call 4 BODACC endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bodacc-fr/get-announcement`](../models/bodacc-fr/get-announcement.md) | When an announcement id or bodacc.fr detail URL is known (from search_announcements or a citation) and the full record is needed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bodacc-fr%2Fget-announcement#inspect) |
| [`bodacc-fr/list-announcement-categories`](../models/bodacc-fr/list-announcement-categories.md) | To pick a `family` or `type` code for search_announcements, or to see how announcements are distributed across categories. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bodacc-fr%2Flist-announcement-categories#inspect) |
| [`bodacc-fr/list-departments`](../models/bodacc-fr/list-departments.md) | To translate a department name to the code the search filter needs, or a code in an announcement to its region. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bodacc-fr%2Flist-departments#inspect) |
| [`bodacc-fr/search-announcements`](../models/bodacc-fr/search-announcements.md) | Search French BODACC commercial legal notices by SIREN, company name, department, or date to retrieve filing metadata, court records, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bodacc-fr%2Fsearch-announcements#inspect) |

## Quick start

[Preview `bodacc-fr/get-announcement` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bodacc-fr%2Fget-announcement) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bodacc-fr/get-announcement", "id": "C202602481391"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
