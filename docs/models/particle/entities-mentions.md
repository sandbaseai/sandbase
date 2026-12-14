# Particle Entities Mentions API: pricing, parameters and code examples

`particle/entities-mentions` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use to resolve an entity slug to its record and its linked company or person.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/entities-mentions", "id": "ryan-day"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/entities-mentions', {'id': 'ryan-day'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/entities-mentions", {
  "id": "ryan-day"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/entities-mentions", sandbase.Params{
	"id": "ryan-day",
})
```

Same call via the path form: `POST /v1/api/particle/entities-mentions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Entity slug (sam-altman, apple) or id. A person slug also resolves, to that person's linked entity.  |

## Details

This endpoint returns a single knowledge-graph entity record matching a given identifier or slug. It provides the entity's name, type, description, external links, and references to associated person or company records. It requires an entity ID, entity slug, or linked person slug provided via the id parameter.

### Use cases

- Resolving an entity or person slug into a canonical entity ID and profile metadata.
- Obtaining an entity's linked person ID to query deeper personal profiles.
- Displaying entity summary cards with an image, Wikipedia link, and brief description.
- Validating the category type of an entity before fetching related podcast appearances.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/entities-mentions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "ryan-day"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Entity slug (sam-altman, apple) or id. A person slug also resolves, to that person's linked entity. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "description": "American football coach",
  "id": "4cdLogADQpwycpL",
  "image_url": "https://cdn.particle.pro/url/media/kge/m/012prkxg/b82bbd339278b8b08ea24279bd88117104fe47ee2810df6f8d4e1766485ffc20",
  "name": "Ryan Day",
  "person": {
    "id": "6f4FefbjfX4Nll78K0yAMB"
  },
  "slug": "ryan-day",
  "type": {
    "name": "Person",
    "slug": "person"
  },
  "wikipedia_url": "https://en.wikipedia.org/wiki/Ryan_Day"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | The unique identifier of the knowledge-graph entity. |
| `name` | The full display name of the entity. |
| `slug` | The URL-safe slug string representing the entity. |
| `description` | A brief text description or professional summary of the entity. |
| `image_url` | A direct URL to an avatar or representative image of the entity. |
| `type.name` | The display name of the entity type, such as Person. |
| `type.slug` | The slug identifier for the entity classification. |
| `person.id` | The unique identifier of the linked person record, if applicable. |
| `wikipedia_url` | The full URL to the entity's primary Wikipedia article. |

### Notes

- The id request parameter accepts either an entity ID, an entity slug (such as apple or ryan-day), or a linked person slug.
- To find transcript lines where this entity is mentioned, query [particle/podcasts-mentions](/apis/particle/podcasts-mentions).
- To list podcast episodes where this entity appears or is discussed, pass the entity id to [particle/podcasts-episodes-list](/apis/particle/podcasts-episodes-list).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/entities-mentions.json`](../../../catalog/models/particle/entities-mentions.json) · Store page: https://www.sandbase.ai/model/particle/entities-mentions
