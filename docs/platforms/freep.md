# Freep API: 5 endpoints with pricing and code examples

Call 5 Freep endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`freep-nl/assignment-stats`](../models/freep-nl/assignment-stats.md) | Pull annual interim assignment statistics by segment and year. Review monthly posting volumes alongside maximum hourly rate distribution… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=freep-nl%2Fassignment-stats#inspect) |
| [`freep-nl/get-assignment`](../models/freep-nl/get-assignment.md) | The full description, deadline, source posting and requirements of an assignment found through list_assignments or search_assignments, or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=freep-nl%2Fget-assignment#inspect) |
| [`freep-nl/list-assignments`](../models/freep-nl/list-assignments.md) | A complete export or a category / province slice of currently open Dutch public-sector interim assignments; the slug of every item feeds… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=freep-nl%2Flist-assignments#inspect) |
| [`freep-nl/list-staffingdesks`](../models/freep-nl/list-staffingdesks.md) | Which public-sector organisations post interim assignments, through which broker and on which platform, by province or organisation type. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=freep-nl%2Flist-staffingdesks#inspect) |
| [`freep-nl/search-assignments`](../models/freep-nl/search-assignments.md) | Search Dutch interim assignments using keyword queries. Filter by province and segment to retrieve matching contract postings and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=freep-nl%2Fsearch-assignments#inspect) |

## Quick start

[Preview `freep-nl/assignment-stats` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=freep-nl%2Fassignment-stats) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "freep-nl/assignment-stats", "segment": "ICT Informatievoorziening", "year": 2010}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
