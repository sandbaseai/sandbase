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

This API returns a list of identifiers for Benzinga news stories that have been withdrawn or retracted. It accepts optional pagination parameters (`page`, `pageSize`) and an `updatedSince` timestamp to filter for removals logged after a specific time. Each returned record contains only the story ID and the removal timestamp, without article body or headline content.

### Use cases

- Purge retracted articles from local storage to remain compliant with content licensing agreements.
- Delete withdrawn stories from customer-facing search indexes and news feeds.
- Filter out retracted articles when training quantitative models or calculating historical news sentiment.
- Reconcile a local news database after downtime by querying removals that occurred since the last sync timestamp.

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

### Response fields

| Field | Meaning |
|---|---|
| `[].id` | Unique integer identifier of the retracted story that must be dropped from local copies. |
| `[].updated` | Timestamp indicating when the retraction was recorded, formatted as an RFC 2822 date string with timezone offset. |

### Notes

- The `updatedSince` parameter expects a UTC Unix timestamp in seconds to return only removals recorded since that time.
- Pagination is offset-based via `page` and `pageSize` (maximum 1,000), with the total offset (`page` multiplied by `pageSize`) capped at 10,000.
- The endpoint returns an empty array when no stories have been withdrawn within the requested timeframe.
- This feed only lists withdrawals and contains no article text; use [benzinga/news-search](/apis/benzinga/news-search) to retrieve story content.
- Data comes from Benzinga and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/benzinga/news-removed.json`](../../../catalog/models/benzinga/news-removed.json) · Store page: https://www.sandbase.ai/model/benzinga/news-removed
