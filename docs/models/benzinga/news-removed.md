# Benzinga News Removed API: pricing, parameters and code examples

`benzinga/news-removed` · data API · Benzinga · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.001 per call · **Modes:** sync

Use this when you keep a copy of Benzinga news and need to know which stories have been withdrawn so you can drop them, which Schedule C.10 requires.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "benzinga/news-removed"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('benzinga/news-removed', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("benzinga/news-removed", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "benzinga/news-removed", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/benzinga/news-removed` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page offset. Upstream caps pageSize multiplied by page at 10000, so narrow with updatedSince rather than paging deep.  |
| `pageSize` | number |  | Number of removal records returned, maximum 1000. Raise it when reconciling a backlog in one call.  |
| `updatedSince` | number |  | Unix timestamp in UTC; set it to the time of your last sync so you only receive removals recorded since then.  |

## Details

Stories Benzinga has withdrawn, flattened to one list from the keyed groups the endpoint answers with. drop every id here from any copy you hold; the feed never carries the story itself.

### When to use

Use this when you keep a copy of Benzinga news and need to know which stories have been withdrawn so you can drop them, which Schedule C.10 requires. It never returns story content; for the stories themselves use news/search.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/benzinga/news-removed" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | Page offset. Upstream caps pageSize multiplied by page at 10000, so narrow with updatedSince rather than paging deep. |
| `pageSize` | number | No | Number of removal records returned, maximum 1000. Raise it when reconciling a backlog in one call. |
| `updatedSince` | number | No | Unix timestamp in UTC; set it to the time of your last sync so you only receive removals recorded since then. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "id": 40844452,
    "updated": "Sun, 13 Dec 2026 16:47:42 -0400"
  }
]
```

### Notes

- Data comes from Benzinga and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/benzinga/news-removed.json`](../../../catalog/models/benzinga/news-removed.json) · Store page: https://www.sandbase.ai/model/benzinga/news-removed
