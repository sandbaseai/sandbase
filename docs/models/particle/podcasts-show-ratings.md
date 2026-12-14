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
  -d '{"model": "particle/podcasts-show-ratings", "id": "the-daily"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-show-ratings', {'id': 'the-daily'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-show-ratings", {
  "id": "the-daily"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-show-ratings", sandbase.Params{
	"id": "the-daily",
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

This API retrieves individual listener reviews and ratings for a podcast show, ordered from newest to oldest. It requires a podcast identifier—such as a valid Particle podcast slug, internal Particle ID, or Apple collection ID—and supports optional filters for star counts, platforms, locales, and publication dates.

### Use cases

- Analyze recent listener feedback and sentiment for a specific podcast.
- Monitor low-star reviews to identify technical or editorial issues reported by listeners.
- Track audience reception across specific storefronts and locales.
- Surface authentic listener testimonials and review quotes for display in media apps.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-show-ratings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "the-daily"}'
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "author_display_name": "fmsdxt",
      "author_uri": "https://itunes.apple.com/us/reviews/id346955935",
      "body": "This is exactly why people are losing trust in the New York Times.\n\nWith everything happening after the murder of Jacky Liang by three teenagers, including p...",
      "id": "3ouCyCqSvjsDMNaLi4i3vc",
      "link_href": "https://itunes.apple.com/us/review?id=1200361736&type=Podcast",
      "locale": "us",
      "platform_rating_id": "14906230142",
      "platform_slug": "apple",
      "posted_at": "2026-12-13T02:34:42Z",
      "stars": 1,
      "title": "Biased and selective reporting."
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque string used to retrieve the next page of results. |
| `has_more` | A boolean indicating whether additional review records are available. |
| `data[].id` | The unique Particle identifier for the review entry. |
| `data[].stars` | The star rating assigned by the reviewer, represented as an integer. |
| `data[].title` | The headline or title of the review left by the listener. |
| `data[].body` | The full text content of the listener's review. |
| `data[].posted_at` | The date and time the rating was published, formatted as an ISO 8601 timestamp in UTC. |
| `data[].locale` | The platform storefront or country code where the review was published, such as 'us'. |
| `data[].author_display_name` | The public username or display handle of the listener who submitted the review. |
| `data[].link_href` | The URL linking directly to the review submission page on the host platform. |

### Notes

- Podcast slugs must be acquired directly from API responses, as manually constructed slugs will return a 404.
- Date filters `since` and `until` must be formatted as ISO 8601 strings.
- Pagination is handled via the opaque `cursor` field; all original query filters must be included when making subsequent requests.
- For aggregate metrics, star distributions, and historical averages instead of raw reviews, use [particle/podcasts-show-ratings-summary](/apis/particle/podcasts-show-ratings-summary).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-show-ratings.json`](../../../catalog/models/particle/podcasts-show-ratings.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-show-ratings
