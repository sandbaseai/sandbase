# Particle Podcasts Topics API: pricing, parameters and code examples

`particle/podcasts-topics` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use to see which subject areas have the most shows.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-topics"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-topics', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-topics", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-topics", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/podcasts-topics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

The Particle Podcasts Topics API returns top-level podcast topics sorted by show volume. It accepts optional pagination parameters, including a record limit and an opaque cursor to retrieve subsequent pages.

### Use cases

- Identify which broad subject categories contain the highest volume of podcast shows.
- Populate high-level category navigation menus in podcast directories and listening apps.
- Retrieve topic identifiers to filter show listings in downstream endpoints.
- Track and compare overall catalog distributions across major podcast genres.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-topics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "ancestry_path": "E-sJ7",
      "id": "FMABRApV",
      "name": "Society",
      "podcast_count": 108480,
      "slug": "society"
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque string used to retrieve the next page of results. |
| `has_more` | A boolean indicating whether additional pages of topics are available. |
| `data[]` | A list of top-level podcast topic records ordered by podcast count. |
| `data[].id` | The unique identifier for the topic. |
| `data[].name` | The display name of the topic category. |
| `data[].slug` | A URL-friendly, lowercase string representation of the topic name. |
| `data[].podcast_count` | The total integer count of podcast shows associated with the topic. |
| `data[].ancestry_path` | An internal hierarchical path string representing the topic's taxonomy node. |

### Notes

- Pagination is handled using the `limit` integer and the opaque `cursor` string returned in previous responses.
- Omit the `cursor` parameter on the initial request, but keep any other parameters consistent when paginating.
- For the full hierarchical taxonomy beyond top-level topics, use [particle/entities-topics](/apis/particle/entities-topics).
- To list specific podcast shows assigned to a retrieved `id`, query [particle/podcasts-list](/apis/particle/podcasts-list) with the `topic_id` parameter.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-topics.json`](../../../catalog/models/particle/podcasts-topics.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-topics
