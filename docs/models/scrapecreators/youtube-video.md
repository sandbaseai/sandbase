# ScrapeCreators Youtube Video API: pricing, parameters and code examples

`scrapecreators/youtube-video` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Fetches full details for a YouTube video or short, including title, description, thumbnail, view count (views), like count (likes), comment count, post date, duration, genre, keywords, chapters, collaborators, and…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/youtube-video", "url": "<url>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/youtube-video', {'url': '<url>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/youtube-video", {
  "url": "<url>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/youtube-video", sandbase.Params{
	"url": "<url>",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/youtube-video` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | YouTube video or short URL.  |
| `language` | string |  | Preferred response language (mapped to Accept-Language header; not guaranteed due to YouTube localization behavior). 2 letter language code, ie 'en', 'es', 'fr' etc.  |

## Details

One object. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Fetches full details for a YouTube video or short, including title, description, thumbnail, view count (views), like count (likes), comment count, post date, duration, genre, keywords, chapters, collaborators, and available caption track URLs (captionTracks). Transcript text is not included. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/youtube-video" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "<url>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | YouTube video or short URL. |
| `language` | string | No | Preferred response language (mapped to Accept-Language header; not guaranteed due to YouTube localization behavior). 2 letter language code, ie 'en', 'es', 'fr' etc. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "success": false,
  "id": "<id>",
  "thumbnail": "<thumbnail>",
  "url": "<url>",
  "publishDate": "<publishDate>",
  "type": "<type>",
  "title": "<title>",
  "descriptionLinks": [],
  "commentCountText": "<commentCountText>",
  "commentCountInt": 0,
  "likeCountText": "<likeCountText>",
  "likeCountInt": 0
}
```

### Notes

- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/youtube-video.json`](../../../catalog/models/scrapecreators/youtube-video.json) · Store page: https://www.sandbase.ai/model/scrapecreators/youtube-video
