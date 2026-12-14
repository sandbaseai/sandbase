# Kickstarter List Categories API: pricing, parameters and code examples

`kickstarter/list-categories` · data API · Kickstarter · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find category ids and tag slugs for search_projects.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kickstarter/list-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kickstarter/list-categories', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("kickstarter/list-categories", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "kickstarter/list-categories", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/kickstarter/list-categories` with the body above minus `model`.

## Details

Kickstarter's category tree and featured tag collections from the home page (GET /, `data-subcategories`, `data-tags`, `data-metrics`): 15 top-level categories with their subcategories (ids for `category_id`, slugs, discover URLs), the open-call / spotlight / on-our-radar tag slugs (for `tag`), and site-wide pledge totals.

### When to use

Find category ids and tag slugs for search_projects.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kickstarter/list-categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "categories": [
    {
      "id": 1,
      "name": "Art",
      "slug": "art",
      "subcategories": [
        {
          "id": 287,
          "name": "Ceramics",
          "parent_id": 1,
          "slug": "ceramics",
          "url": "https://www.kickstarter.com/discover/categories/art/ceramics"
        }
      ],
      "url": "https://www.kickstarter.com/discover/categories/art"
    }
  ],
  "category_count": 15,
  "metrics": {
    "number_of_pledges": 113722244,
    "number_of_projects": 312093,
    "total_dollars_pledged": 10494428227
  },
  "observed_at_ms": 1797196962721,
  "source_url": "https://www.kickstarter.com/",
  "subcategory_count": 153,
  "tags": {
    "on_our_radar": [
      {
        "id": 699,
        "name": "Collectibles",
        "slug": "collectibles",
        "url": "https://www.kickstarter.com/discover/tags/collectibles"
      }
    ],
    "open_calls": [
      {
        "id": 218,
        "name": "Make 100",
        "slug": "make-100",
        "url": "https://www.kickstarter.com/discover/tags/make-100"
      }
    ],
    "spotlights": [
      {
        "id": 637,
        "name": "AANHPI Creators",
        "slug": "spotlight-on-aanhpi-creators",
        "url": "https://www.kickstarter.com/discover/tags/spotlight-on-aanhpi-creators"
      }
    ]
  }
}
```

### Notes

- Data comes from Kickstarter and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kickstarter/list-categories.json`](../../../catalog/models/kickstarter/list-categories.json) · Store page: https://www.sandbase.ai/model/kickstarter/list-categories
