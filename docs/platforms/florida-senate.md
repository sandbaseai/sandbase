# Florida Senate API: 5 endpoints with pricing and code examples

Call 5 Florida Senate endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`flsenate/get-bill`](../models/flsenate/get-bill.md) | Inspecting a specific Florida Senate bill's title, summary, and chronological bill history. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=flsenate%2Fget-bill#inspect) |
| [`flsenate/get-statute`](../models/flsenate/get-statute.md) | Reading the official statutory text and catchline of a Florida Statutes section. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=flsenate%2Fget-statute#inspect) |
| [`flsenate/list-bills`](../models/flsenate/list-bills.md) | Browsing or filtering Florida legislative bills by session, bill number, title, or sponsor. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=flsenate%2Flist-bills#inspect) |
| [`flsenate/list-committees`](../models/flsenate/list-committees.md) | Discovering Florida Senate committees, their short codes, and committee pages. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=flsenate%2Flist-committees#inspect) |
| [`flsenate/list-senators`](../models/flsenate/list-senators.md) | Looking up current Florida State Senators by name, county, district, or party. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=flsenate%2Flist-senators#inspect) |

## Quick start

[Preview `flsenate/get-bill` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=flsenate%2Fget-bill) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "flsenate/get-bill", "bill_number": "SB 2"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
