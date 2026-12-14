# Particle Entities Topic API: pricing, parameters and code examples

`particle/entities-topic` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use to place a topic in the taxonomy and see its neighbours.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/entities-topic", "id": "FMABRApV"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/entities-topic', {'id': 'FMABRApV'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/entities-topic", {
  "id": "FMABRApV"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/entities-topic", sandbase.Params{
	"id": "FMABRApV",
})
```

Same call via the path form: `POST /v1/api/particle/entities-topic` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Topic id, ancestry slug (technology/artificial-intelligence) or path hash.  |

## Details

The Particle Entities Topic API retrieves classification details for a single topic within the taxonomy, including its breadcrumb paths and its most prominent direct child topics. Requests require a single `id` parameter, which can be an internal topic ID, an ancestry slug, or a path hash. The endpoint returns structural taxonomy metadata rather than podcasts or transcript text.

### Use cases

- Locate a specific topic within the larger classification hierarchy.
- Display top subcategories for category-based browsing interfaces.
- Resolve human-readable topic slugs into permanent topic IDs.
- Determine the total number of subtopics nested beneath a high-level category.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/entities-topic" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "FMABRApV"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Topic id, ancestry slug (technology/artificial-intelligence) or path hash. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ancestry_path": "E-sJ7",
  "children": [
    {
      "ancestry": "Society",
      "ancestry_path": "E-sJ7hBD5q",
      "id": "11PVp7xpj6",
      "name": "Social Issues",
      "slug": "society/social-issues"
    }
  ],
  "id": "FMABRApV",
  "name": "Society",
  "slug": "society",
  "total_children": 30632
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | The unique alphanumeric identifier for the topic. |
| `name` | The plain-text display name of the topic. |
| `slug` | The URL-safe path slug representing the topic. |
| `ancestry_path` | The internal path hash representing the topic's location in the taxonomy tree. |
| `total_children` | The total integer count of descendant topics nested under this topic. |
| `children[]` | A capped list of the most prominent direct subtopics. |
| `children[].id` | The unique alphanumeric identifier for the child topic. |
| `children[].name` | The plain-text display name of the child topic. |
| `children[].slug` | The full hierarchical URL slug for the child topic, such as 'society/social-issues'. |
| `children[].ancestry` | The display name of the parent topic in the taxonomy. |

### Notes

- The `id` input accepts an internal identifier (such as `FMABRApV`), a path hash, or an ancestry slug (such as `technology/artificial-intelligence`).
- The `children` array is capped at top items; to paginate through all child topics under a given parent ID, use [particle/entities-topics](/apis/particle/entities-topics).
- This endpoint only returns taxonomy structure; use [particle/podcasts-list](/apis/particle/podcasts-list) or [particle/podcasts-episodes-list](/apis/particle/podcasts-episodes-list) to find media items assigned to a topic.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/entities-topic.json`](../../../catalog/models/particle/entities-topic.json) · Store page: https://www.sandbase.ai/model/particle/entities-topic
