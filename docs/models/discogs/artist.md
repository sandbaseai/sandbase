# Discogs Artist API: pricing, parameters and code examples

`discogs/artist` · data API · Discogs · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

One Discogs artist or group by artist ID: name, real name, profile text, name variations, aliases, members (for groups) or groups (for people), external URLs and images.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "discogs/artist", "artist_id": "3840"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('discogs/artist', {'artist_id': '3840'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("discogs/artist", {
  "artist_id": "3840"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "discogs/artist", sandbase.Params{
	"artist_id": "3840",
})
```

Same call via the path form: `POST /v1/api/discogs/artist` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `artist_id` | string | yes | Discogs artist ID from search or a release's artists list, or from a discogs.com/artist/<id> URL.  |

## Details

One Discogs artist or group by artist ID: name, real name, profile text, name variations, aliases, members (for groups) or groups (for people), external URLs and images.

### When to use

One Discogs artist or group by artist ID: name, real name, profile text, name variations, aliases, members (for groups) or groups (for people), external URLs and images.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/discogs/artist" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"artist_id": "3840"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `artist_id` | string | Yes | Discogs artist ID from search or a release's artists list, or from a discogs.com/artist/<id> URL. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "aliases": [
    {
      "id": 840842,
      "name": "On A Friday",
      "resource_url": null
    }
  ],
  "data_quality": null,
  "groups": [],
  "id": 3840,
  "images": [
    {
      "height": 2418,
      "thumbnail_url": "https://i.discogs.com/CddzF4iIebRlkzKwQdygR9FsMN-fe8KGtOUFlu5wy7g/rs:fit/g:sm/q:40/h:300/w:300/czM6Ly9kaXNjb2dz/LWRhdGFiYXNlLWlt/YWdlcy9BLTM4NDAt/MTc2MTY5NDA...",
      "type": "primary",
      "url": "https://i.discogs.com/1rOFEc5UAgD22TTmUwBfBmyRCGM3vdM8ghTG-C2iQtU/rs:fit/g:sm/q:90/h:600/w:446/czM6Ly9kaXNjb2dz/LWRhdGFiYXNlLWlt/YWdlcy9BLTM4NDAt/MTc2MTY5NDA...",
      "width": 1800
    }
  ],
  "members": [
    {
      "active": true,
      "id": 365785,
      "name": "Colin Greenwood",
      "resource_url": null
    }
  ],
  "name": "Radiohead",
  "name_variations": [
    "Radio Head"
  ],
  "observed_at_ms": 1796222400000,
  "profile": "Electronic and alternative rock (modern rock) band from Oxfordshire, England (United Kingdom).\n\nThe name Radiohead comes from the Talking Heads song, \"Radio ...",
  "real_name": null,
  "releases_url": null,
  "resource_url": null,
  "source_url": "https://www.discogs.com/service/catalog/api/graphql?operationName=ArtistData&variables=%7B%22discogsId%22%3A3840%7D&extensions=%7B%22persistedQuery%22%3A%7B%...",
  "url": "https://www.discogs.com/artist/3840-Radiohead",
  "urls": [
    "https://www.radiohead.com/"
  ]
}
```

### Notes

- Data comes from Discogs and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/discogs/artist.json`](../../../catalog/models/discogs/artist.json) · Store page: https://www.sandbase.ai/model/discogs/artist
