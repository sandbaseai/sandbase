# Discogs Master API: pricing, parameters and code examples

`discogs/master` · data API · Discogs · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

One Discogs master release (the grouping of all pressings of the same album or single) by master ID: title, artists, original year, main release ID, genres, styles, canonical tracklist, images, videos and marketplace…

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "discogs/master", "master_id": "2507"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('discogs/master', {'master_id': '2507'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("discogs/master", {
  "master_id": "2507"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "discogs/master", sandbase.Params{
	"master_id": "2507",
})
```

Same call via the path form: `POST /v1/api/discogs/master` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `master_id` | string | yes | Discogs master ID from search or artist_releases, or from a discogs.com/master/<id> URL.  |

## Details

One Discogs master release (the grouping of all pressings of the same album or single) by master ID: title, artists, original year, main release ID, genres, styles, canonical tracklist, images, videos and marketplace summary. Use master_versions to list its pressings.

### When to use

One Discogs master release (the grouping of all pressings of the same album or single) by master ID: title, artists, original year, main release ID, genres, styles, canonical tracklist, images, videos and marketplace summary. Use master_versions to list its pressings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/discogs/master" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"master_id": "2507"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `master_id` | string | Yes | Discogs master ID from search or artist_releases, or from a discogs.com/master/<id> URL. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "artists": [
    {
      "id": 3840,
      "join": null,
      "name": "Radiohead",
      "name_variation": null,
      "resource_url": null,
      "role": null,
      "tracks": null
    }
  ],
  "data_quality": null,
  "genres": [
    "Electronic"
  ],
  "id": 2507,
  "images": [
    {
      "height": 575,
      "thumbnail_url": "https://i.discogs.com/rm3js_uZSLM068qxhOFQajO-KKhbR38dIgks6M5x63o/rs:fit/g:sm/q:40/h:300/w:300/czM6Ly9kaXNjb2dz/LWRhdGFiYXNlLWlt/YWdlcy9SLTE3Mzk4/MC0xMzg1Mjc...",
      "type": "primary",
      "url": "https://i.discogs.com/rxXrWmyazLPh1vpv6kQ__GMwmFlqQyXcKTysfqm2Lbg/rs:fit/g:sm/q:90/h:575/w:600/czM6Ly9kaXNjb2dz/LWRhdGFiYXNlLWlt/YWdlcy9SLTE3Mzk4/MC0xMzg1Mjc...",
      "width": 600
    }
  ],
  "lowest_price": 2,
  "main_release_id": 173980,
  "main_release_url": "https://www.discogs.com/release/173980-Radiohead-Amnesiac",
  "most_recent_release_id": null,
  "most_recent_release_url": null,
  "num_for_sale": 979,
  "observed_at_ms": 1796222400000,
  "resource_url": null,
  "source_url": "https://www.discogs.com/master/2507",
  "styles": [
    "Alternative Rock"
  ],
  "title": "Amnesiac",
  "tracklist": [
    {
      "artists": [],
      "duration": null,
      "extra_artists": [],
      "position": "A1",
      "sub_tracks": [],
      "title": "Packt Like Sardines In A Crushd Tin Box",
      "type": "track"
    }
  ],
  "url": "https://www.discogs.com/master/2507-Radiohead-Amnesiac",
  "versions_url": null,
  "videos": [
    {
      "description": "Motion Picture House - KID A MNESIA the movie and art installation by Radiohead - is making its first four stops in Brooklyn, Chicago, Ciudad de México, and ...",
      "duration_seconds": 297,
      "embeddable": null,
      "title": "Radiohead - Pyramid Song",
      "url": "https://www.youtube.com/watch?v=3M_Gg1xAHE4"
    }
  ],
  "year": 2001
}
```

### Notes

- Data comes from Discogs through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/discogs/master.json`](../../../catalog/models/discogs/master.json) · Store page: https://www.sandbase.ai/model/discogs/master
