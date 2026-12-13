# Discogs Release API: pricing, parameters and code examples

`discogs/release` · data API · Discogs · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

One Discogs release (a specific pressing or edition) by release ID: artists, labels with catalog numbers, companies and pressing plants, formats and their descriptions, identifiers (barcodes, matrix/runout etchings,…

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "discogs/release", "release_id": "249504"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('discogs/release', {'release_id': '249504'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("discogs/release", {
  "release_id": "249504"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "discogs/release", sandbase.Params{
	"release_id": "249504",
})
```

Same call via the path form: `POST /v1/api/discogs/release` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `release_id` | string | yes | Discogs release ID from search, master_versions, artist_releases or label_releases, or from a discogs.com/release/<id> URL.  |

## Details

One Discogs release (a specific pressing or edition) by release ID: artists, labels with catalog numbers, companies and pressing plants, formats and their descriptions, identifiers (barcodes, matrix/runout etchings, label codes), tracklist, notes, images, videos, marketplace count and lowest price, community have/want and rating.

### When to use

One Discogs release (a specific pressing or edition) by release ID: artists, labels with catalog numbers, companies and pressing plants, formats and their descriptions, identifiers (barcodes, matrix/runout etchings, label codes), tracklist, notes, images, videos, marketplace count and lowest price, community have/want and rating.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/discogs/release" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"release_id": "249504"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `release_id` | string | Yes | Discogs release ID from search, master_versions, artist_releases or label_releases, or from a discogs.com/release/<id> URL. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "artists": [
    {
      "id": 72872,
      "join": null,
      "name": "Rick Astley",
      "name_variation": null,
      "resource_url": null,
      "role": null,
      "tracks": null
    }
  ],
  "artists_sort": "Rick Astley",
  "community": {
    "have": null,
    "rating_average": 3.88,
    "rating_count": 252,
    "want": null
  },
  "companies": [
    {
      "catno": null,
      "entity_type": null,
      "entity_type_name": "Phonographic Copyright",
      "id": 82835,
      "name": "BMG Records (UK) Ltd.",
      "resource_url": null
    }
  ],
  "country": "UK",
  "data_quality": "Review Changes",
  "date_added": null,
  "date_changed": null,
  "estimated_weight_grams": null,
  "extra_artists": [
    {
      "id": 547352,
      "join": null,
      "name": "Me Company",
      "name_variation": "Me Co",
      "resource_url": null,
      "role": "Design",
      "tracks": null
    }
  ],
  "format_quantity": 1,
  "formats": [
    {
      "descriptions": [
        "7\""
      ],
      "name": "Vinyl",
      "qty": 1,
      "text": "CBS Pressing"
    }
  ],
  "genres": [
    "Electronic"
  ],
  "id": 249504,
  "identifiers": [
    {
      "description": null,
      "type": "Barcode",
      "value": "5012394144777"
    }
  ],
  "images": [
    {
      "height": 600,
      "thumbnail_url": "https://i.discogs.com/ogv0j2FCgzO0Ihhl9HyUITpMYif3qabIMpaGUx_n3SM/rs:fit/g:sm/q:40/h:300/w:300/czM6Ly9kaXNjb2dz/LWRhdGFiYXNlLWlt/YWdlcy9SLTI0OTUw/NC0xMzM0NTk...",
      "type": "primary",
      "url": "https://i.discogs.com/-DPFA5hKT8i91jnjn4rLB1zSiuUBFTrGWspu1TpLV30/rs:fit/g:sm/q:90/h:600/w:600/czM6Ly9kaXNjb2dz/LWRhdGFiYXNlLWlt/YWdlcy9SLTI0OTUw/NC0xMzM0NTk...",
      "width": 600
    }
  ],
  "labels": [
    {
      "catno": "PB 41447",
      "entity_type": null,
      "entity_type_name": "Label",
      "id": 895,
      "name": "RCA",
      "resource_url": null
    }
  ],
  "lowest_price": null,
  "master_id": 96559,
  "master_url": "https://www.discogs.com/master/96559-Rick-Astley-Never-Gonna-Give-You-Up",
  "notes": "UK Release has a black label with the text \"Manufactured In England\" printed on it.\n\nSleeve:\n℗ 1987 • BMG Records (UK) Ltd. © 1987 • BMG Records (UK) Ltd.\nDi...",
  "num_for_sale": 119,
  "observed_at_ms": 1797167794094,
  "released": "1987-07-00",
  "released_formatted": null,
  "resource_url": null,
  "series": [],
  "source_url": "https://www.discogs.com/service/catalog/api/graphql?operationName=AllReleaseData&variables=%7B%22discogsId%22%3A249504%7D&extensions=%7B%22persistedQuery%22%...",
  "status": null,
  "styles": [
    "Euro-Disco"
  ],
  "title": "Never Gonna Give You Up",
  "tracklist": [
    {
      "artists": [],
      "duration": "3:32",
      "extra_artists": [],
      "position": "A",
      "sub_tracks": [],
      "title": "Never Gonna Give You Up",
      "type": "track"
    }
  ],
  "url": "https://www.discogs.com/release/249504-Rick-Astley-Never-Gonna-Give-You-Up",
  "videos": [
    {
      "description": null,
      "duration_seconds": 213,
      "embeddable": null,
      "title": "Rick Astley - Never Gonna Give You Up (Official Video)",
      "url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    }
  ],
  "year": 1987
}
```

### Notes

- Data comes from Discogs through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/discogs/release.json`](../../../catalog/models/discogs/release.json) · Store page: https://www.sandbase.ai/model/discogs/release
