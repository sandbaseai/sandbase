# Discogs Artist Releases API: pricing, parameters and code examples

`discogs/artist-releases` · data API · Discogs · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Releases by an artist (their discography as Discogs credits it), one page at a time: masters and standalone releases as discogs.com groups them, with year, format and label, ordered by year.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "discogs/artist-releases", "artist_id": "3840"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('discogs/artist-releases', {'artist_id': '3840'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("discogs/artist-releases", {
  "artist_id": "3840"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "discogs/artist-releases", sandbase.Params{
	"artist_id": "3840",
})
```

Same call via the path form: `POST /v1/api/discogs/artist-releases` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Result page, 1-based.  |
| `sort` | string |  | Sort field. discogs.com orders an artist's releases by year only, so title and format are rejected.  |
| `per_page` | number |  | Results per page, 1 to 100.  |
| `artist_id` | string | yes | Discogs artist ID.  |
| `sort_order` | string |  | Sort order.  |

## Details

Returns a paginated discography for a given Discogs artist ID, grouping works into master releases and standalone releases ordered by year. Each entry provides metadata including format, record label, year, and thumbnail image links. The request requires an artist ID and optionally accepts pagination and sort parameters.

### Use cases

- Displaying a chronological discography on an artist profile page.
- Cataloging an artist's master albums and distinct standalone singles.
- Locating Discogs release and master IDs to fetch full tracklists using detail endpoints.
- Analyzing release year distributions and primary record labels across an artist's career.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/discogs/artist-releases" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"artist_id": "3840"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `artist_id` | string | Yes | Discogs artist ID. |
| `page` | number | No | Result page, 1-based. |
| `per_page` | number | No | Results per page, 1 to 100. |
| `sort` | string | No | Sort field. discogs.com orders an artist's releases by year only, so title and format are rejected. |
| `sort_order` | string | No | Sort order. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "artist_id": 3840,
  "count": 25,
  "observed_at_ms": 1797167792188,
  "pagination": {
    "next_page": 2,
    "page": 1,
    "pages": 11,
    "per_page": 25,
    "total": 252
  },
  "releases": [
    {
      "artist": "Radiohead",
      "community": {
        "in_collection": null,
        "in_wantlist": null
      },
      "format": "Vinyl, LP, Album",
      "id": 13344,
      "label": "Parlophone",
      "main_release_id": 339574,
      "resource_url": null,
      "role": null,
      "status": null,
      "thumbnail_url": "https://i.discogs.com/_guhE1Sjqy02KaEUJ-UmfRlSRkG7nrOyFleeORj93Es/rs:fit/g:sm/q:40/h:300/w:300/czM6Ly9kaXNjb2dz/LWRhdGFiYXNlLWlt/YWdlcy9SLTMzOTU3/NC0xMjQzODk...",
      "title": "Pablo Honey",
      "type": "master",
      "url": "https://www.discogs.com/master/13344-Radiohead-Pablo-Honey",
      "year": 1993
    }
  ],
  "source_url": "https://www.discogs.com/service/catalog/api/graphql?operationName=ArtistDiscographyData&variables=%7B%22anv%22%3A%22%22%2C%22category%22%3A%22Releases%22%2C%..."
}
```

### Response fields

| Field | Meaning |
|---|---|
| `artist_id` | The numeric ID of the artist on Discogs. |
| `count` | The number of release records returned in the current page. |
| `pagination.page` | The current page number of the paginated results. |
| `pagination.pages` | The total number of available pages for the artist's releases. |
| `pagination.total` | The total number of releases associated with the artist. |
| `releases[].id` | The Discogs ID for the item, representing either a master release ID or an individual release ID. |
| `releases[].type` | The entry category, either 'master' for release groups or 'release' for standalone items. |
| `releases[].title` | The title of the release or master entry. |
| `releases[].main_release_id` | The ID of the primary release associated with a master entry, or null for standalone releases. |
| `releases[].year` | The four-digit release year, or null if unrecorded. |

### Notes

- Pagination is configured via 'page' (1-based) and 'per_page' (ranging from 1 to 100 items).
- Sorting only supports the 'year' field; other fields such as title or format are rejected.
- Data comes from Discogs and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/discogs/artist-releases.json`](../../../catalog/models/discogs/artist-releases.json) · Store page: https://www.sandbase.ai/model/discogs/artist-releases
