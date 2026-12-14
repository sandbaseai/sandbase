# Particle Podcasts Show Ratings API: pricing, parameters and code examples

`particle/podcasts-show-ratings` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use to read what listeners wrote about a show.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-show-ratings", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-show-ratings', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-show-ratings", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-show-ratings", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-show-ratings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `limit` | number |  | Maximum records to return.  |
| `since` | string |  | Lower bound on posted_at, ISO 8601.  |
| `until` | string |  | Upper bound on posted_at, ISO 8601.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `locale` | string |  | Only one platform locale, for example the Apple storefront us.  |
| `min_stars` | number |  | Lower bound on the star rating.  |
| `platform_slug` | string |  | Only ratings from one platform, for example apple.  |

## Details

Individual listener ratings, newest first: stars, optional title and review text, platform and locale. Today's source is Apple Podcasts across the Anglophone storefronts.

### When to use

Use to read what listeners wrote about a show. For the averages and histogram use podcasts/show/ratings-summary.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-show-ratings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `platform_slug` | string | No | Only ratings from one platform, for example apple. |
| `locale` | string | No | Only one platform locale, for example the Apple storefront us. |
| `min_stars` | number | No | Lower bound on the star rating. |
| `since` | string | No | Lower bound on posted_at, ISO 8601. |
| `until` | string | No | Upper bound on posted_at, ISO 8601. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "id": "<id>",
      "platform_rating_id": "<platform_rating_id>",
      "platform_slug": "<platform_slug>",
      "locale": "<locale>",
      "stars": 0,
      "title": "<title>",
      "body": "<body>",
      "author_display_name": "<author_display_name>",
      "author_uri": "<author_uri>",
      "link_href": "<link_href>",
      "posted_at": "<posted_at>"
    }
  ]
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-show-ratings.json`](../../../catalog/models/particle/podcasts-show-ratings.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-show-ratings
