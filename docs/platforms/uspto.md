# USPTO API: 5 endpoints with pricing and code examples

Call 5 USPTO endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`uspto/assignments`](../models/uspto/assignments.md) | You need who owns or has a security interest in a patent or trademark, or the reel/frame of a recorded assignment. | about $0.01 per call |
| [`uspto/patent-document`](../models/uspto/patent-document.md) | You have a patent number, publication number or ppubs guid and need the record itself. | about $0.01 per call |
| [`uspto/patent-search`](../models/uspto/patent-search.md) | Start here to find patents or publications by title, number, assignee, inventor or classification; pass `patents[].guid` to… | about $0.01 per call |
| [`uspto/trademark-search`](../models/uspto/trademark-search.md) | Find trademark serial numbers by mark text; for brand screening use `match: phrase` with `status` and `classes` to isolate live marks in… | about $0.01 per call |
| [`uspto/trademark-status`](../models/uspto/trademark-status.md) | You have a serial or registration number and need the current status and parties of the mark. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "uspto/assignments", "kind": "patent", "property": "11234567", "search_by": "patentNumber"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
