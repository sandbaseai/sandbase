# Nebraska Legislature API: 5 endpoints with pricing and code examples

Call 5 Nebraska Legislature endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nebraskalegislature/get-bill`](../models/nebraskalegislature/get-bill.md) | Looking up Nebraska LB/LR bill metadata, introducer, introduction date, and FloorDocs PDF links. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=nebraskalegislature%2Fget-bill#inspect) |
| [`nebraskalegislature/get-statute`](../models/nebraskalegislature/get-statute.md) | Reading the exact statutory text and catchline of a specific Nebraska Revised Statute section. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=nebraskalegislature%2Fget-statute#inspect) |
| [`nebraskalegislature/get-statute-chapter`](../models/nebraskalegislature/get-statute-chapter.md) | Enumerating statute section numbers and catchlines in a given Nebraska statute chapter. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=nebraskalegislature%2Fget-statute-chapter#inspect) |
| [`nebraskalegislature/list-senators`](../models/nebraskalegislature/list-senators.md) | Retrieving Nebraska state senators, their district numbers, and official landing page URLs. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=nebraskalegislature%2Flist-senators#inspect) |
| [`nebraskalegislature/list-statute-chapters`](../models/nebraskalegislature/list-statute-chapters.md) | Discovering Nebraska Revised Statutes chapter numbers and subject titles. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=nebraskalegislature%2Flist-statute-chapters#inspect) |

## Quick start

[Preview `nebraskalegislature/get-bill` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nebraskalegislature%2Fget-bill) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nebraskalegislature/get-bill", "document_id": 58014}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
