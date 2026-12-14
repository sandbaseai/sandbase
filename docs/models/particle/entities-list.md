# Particle Entities List API: pricing, parameters and code examples

`particle/entities-list` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use for the most-discussed entities overall, in one show, or of one kind, or to fetch several entities by slug at once.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/entities-list"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/entities-list', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/entities-list", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/entities-list", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/entities-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `ids` | string |  | Bulk get: comma-separated entity slugs or ids, up to 100. Other filters and paging are ignored when set; unresolved refs are omitted.  |
| `type` | string |  | Only this entity category slug, from entities/types: person, company, movie, sports-team.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `podcast_id` | string |  | Only entities appearing in this show, by slug, id or Apple collection id.  |

## Details

Returns podcast entities ranked by the number of distinct episodes that mention them. It accepts optional filters for entity type, specific podcast shows, or a bulk list of entity identifiers to fetch specific records.

### Use cases

- Identify the most frequently discussed entities across all indexed podcast episodes.
- List the top entities of a specific category, such as companies or people, mentioned in a show.
- Resolve and retrieve detailed metadata for up to 100 entity slugs or IDs in a single call.
- Filter entity mentions down to a specific podcast using its ID, slug, or Apple collection ID.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/entities-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ids` | string | No | Bulk get: comma-separated entity slugs or ids, up to 100. Other filters and paging are ignored when set; unresolved refs are omitted. |
| `podcast_id` | string | No | Only entities appearing in this show, by slug, id or Apple collection id. |
| `type` | string | No | Only this entity category slug, from entities/types: person, company, movie, sports-team. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.12LBKHX4RhY0ite0hx8Z8O7g",
  "data": [
    {
      "description": "Country in North America",
      "id": "GoNEpqKJk55c",
      "image_url": "https://cdn.particle.pro/url/media/kge/m/09c7w0/848946485f89e289ff98f3e07723535cc4e4d856c70665b968d4be9c9fc100e6",
      "name": "United States",
      "slug": "united-states",
      "type": {
        "name": "Country",
        "slug": "country"
      },
      "wikipedia_url": "https://en.wikipedia.org/wiki/United_States"
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque pagination cursor string to pass in subsequent requests to retrieve the next page of results. |
| `has_more` | A boolean indicating whether additional matching entities are available beyond the current page. |
| `data[].id` | The unique alphanumeric identifier for the entity record. |
| `data[].name` | The display name of the entity, such as a country, organization, or person. |
| `data[].slug` | The URL-safe string identifier for the entity. |
| `data[].description` | A brief summary describing what the entity is. |
| `data[].type.slug` | The categorization slug for the entity, such as 'country' or 'website'. |
| `data[].type.name` | The human-readable category name for the entity. |
| `data[].wikipedia_url` | The full URL to the entity's corresponding Wikipedia article. |
| `data[].company.domain` | The web domain associated with the entity when categorized as a company. |

### Notes

- When providing the `ids` parameter (up to 100 comma-separated identifiers), all other filters and pagination options are ignored, and unrecognized IDs are excluded from the response.
- Cursor-based pagination requires passing the returned `cursor` value with identical filter parameters to fetch subsequent pages.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/entities-list.json`](../../../catalog/models/particle/entities-list.json) · Store page: https://www.sandbase.ai/model/particle/entities-list
