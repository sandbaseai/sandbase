# USPTO API: 5 endpoints with pricing and code examples

Call 5 USPTO endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`uspto/assignments`](../models/uspto/assignments.md) | You need who owns or has a security interest in a patent or trademark, or the reel/frame of a recorded assignment. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=uspto%2Fassignments#inspect) |
| [`uspto/patent-document`](../models/uspto/patent-document.md) | You have a patent number, publication number or ppubs guid and need the record itself. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=uspto%2Fpatent-document#inspect) |
| [`uspto/patent-search`](../models/uspto/patent-search.md) | Start here to find patents or publications by title, number, assignee, inventor or classification; pass `patents[].guid` to… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=uspto%2Fpatent-search#inspect) |
| [`uspto/trademark-search`](../models/uspto/trademark-search.md) | Find trademark serial numbers by mark text; for brand screening use `match: phrase` with `status` and `classes` to isolate live marks in… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=uspto%2Ftrademark-search#inspect) |
| [`uspto/trademark-status`](../models/uspto/trademark-status.md) | You have a serial or registration number and need the current status and parties of the mark. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=uspto%2Ftrademark-status#inspect) |

## Quick start

[Preview `uspto/assignments` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=uspto%2Fassignments) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "uspto/assignments", "kind": "patent", "property": "11234567", "search_by": "patentNumber"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
