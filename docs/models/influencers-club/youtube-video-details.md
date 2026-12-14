# Influencers.club Youtube Video Details API: pricing, parameters and code examples

`influencers-club/youtube-video-details` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.04 per call · **Modes:** sync

Post Details.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.04)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/youtube-video-details", "url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/youtube-video-details', {'url': 'https://www.youtube.com/watch?v=dQw4w9WgXcQ'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/youtube-video-details", {
  "url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/youtube-video-details", sandbase.Params{
	"url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
})
```

Same call via the path form: `POST /v1/api/influencers-club/youtube-video-details` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical YouTube video URL, such as https://www.youtube.com/watch?v=dQw4w9WgXcQ. Short links are unsupported.  |
| `content_type` | string |  | What to return for the video: data (default; video stats, author, caption), comments, or transcript.  |
| `pagination_token` | string |  | pagination token  |

## Details

The YouTube Video Details API retrieves metadata, engagement statistics, captions, or comments for a single YouTube video. It requires a canonical YouTube video URL and an optional parameter specifying whether to return metadata, comments, or transcripts. Responses reflect the structured video object, with optional fields depending on the content type selected.

### Use cases

- Tracking engagement metrics including view, like, and comment counts for competitive video benchmarking.
- Extracting video descriptions, tags, and topic categories for automated content classification.
- Fetching full video transcripts to support text summarization or sentiment analysis pipelines.
- Retrieving audience comment threads to evaluate viewer feedback and community engagement.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/youtube-video-details" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical YouTube video URL, such as https://www.youtube.com/watch?v=dQw4w9WgXcQ. Short links are unsupported. |
| `content_type` | string | No | What to return for the video: data (default; video stats, author, caption), comments, or transcript. |
| `pagination_token` | string | No | pagination token |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {
    "contentDetails": {
      "caption": "true",
      "contentRating": {},
      "definition": "hd",
      "dimension": "2d",
      "duration": "PT3M34S",
      "licensedContent": true,
      "projection": "rectangular"
    },
    "etag": "7FyZRdSzB2oXVefQ1L7rqWheb8g",
    "id": "dQw4w9WgXcQ",
    "kind": "youtube#video",
    "localizations": {
      "en": {
        "description": "The official video for “Never Gonna Give You Up” by Rick Astley. \n\nNever: The Autobiography 📚 OUT NOW! \nFollow this link to get your copy and listen to Rick’...",
        "title": "Rick Astley - Never Gonna Give You Up (Official Video) (4K Remaster)"
      }
    },
    "player": {
      "embedHtml": "<iframe width=\"480\" height=\"270\" src=\"//www.youtube.com/embed/dQw4w9WgXcQ\" frameborder=\"0\" allow=\"accelerometer; autoplay; clipboard-write; encrypted-media; ..."
    },
    "recordingDetails": {},
    "snippet": {
      "categoryId": "10",
      "channelId": "UCuAXFkgsw1L7xaCfnd5JJOw",
      "channelTitle": "Rick Astley",
      "defaultAudioLanguage": "en",
      "defaultLanguage": "en",
      "description": "The official video for “Never Gonna Give You Up” by Rick Astley. \n\nNever: The Autobiography 📚 OUT NOW! \nFollow this link to get your copy and listen to Rick’...",
      "liveBroadcastContent": "none",
      "localized": {
        "description": "The official video for “Never Gonna Give You Up” by Rick Astley. \n\nNever: The Autobiography 📚 OUT NOW! \nFollow this link to get your copy and listen to Rick’...",
        "title": "Rick Astley - Never Gonna Give You Up (Official Video) (4K Remaster)"
      },
      "publishedAt": "2009-10-25T06:57:33Z",
      "tags": [
        "rick astley"
      ],
      "thumbnails": {
        "default": {
          "height": 90,
          "url": "https://i.ytimg.com/vi/dQw4w9WgXcQ/default.jpg",
          "width": 120
        },
        "high": {
          "height": 360,
          "url": "https://i.ytimg.com/vi/dQw4w9WgXcQ/hqdefault.jpg",
          "width": 480
        },
        "maxres": {
          "height": 720,
          "url": "https://i.ytimg.com/vi/dQw4w9WgXcQ/maxresdefault.jpg",
          "width": 1280
        },
        "medium": {
          "height": 180,
          "url": "https://i.ytimg.com/vi/dQw4w9WgXcQ/mqdefault.jpg",
          "width": 320
        },
        "standard": {
          "height": 480,
          "url": "https://i.ytimg.com/vi/dQw4w9WgXcQ/sddefault.jpg",
          "width": 640
        }
      },
      "title": "Rick Astley - Never Gonna Give You Up (Official Video) (4K Remaster)"
    },
    "statistics": {
      "commentCount": "2463704",
      "favoriteCount": "0",
      "likeCount": "19540837",
      "viewCount": "1846791593"
    },
    "status": {
      "embeddable": true,
      "license": "youtube",
      "madeForKids": false,
      "privacyStatus": "public",
      "publicStatsViewable": true,
      "uploadStatus": "processed"
    },
    "topicDetails": {
      "topicCategories": [
        "https://en.wikipedia.org/wiki/Electronic_music"
      ]
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `result.id` | The unique YouTube identifier for the video. |
| `result.snippet.title` | The title of the video as published on YouTube. |
| `result.snippet.channelId` | The unique identifier of the YouTube channel that uploaded the video. |
| `result.snippet.publishedAt` | The date and time the video was published, formatted as an ISO 8601 UTC timestamp. |
| `result.snippet.tags[]` | A list of keyword tags assigned to the video by the uploader. |
| `result.contentDetails.duration` | The playback length of the video formatted as an ISO 8601 duration string (for example, PT3M34S). |
| `result.statistics.viewCount` | The total lifetime view count for the video, represented as a numeric string. |
| `result.statistics.likeCount` | The total number of likes received by the video, represented as a numeric string. |
| `result.statistics.commentCount` | The total number of public comments on the video, represented as a numeric string. |
| `result.topicDetails.topicCategories[]` | An array of Wikipedia URLs describing the high-level topics and genres associated with the video. |

### Notes

- The url parameter must be a canonical YouTube URL (such as https://www.youtube.com/watch?v=...); shortened links are not accepted.
- The content_type parameter accepts 'data' (default), 'comments', or 'transcript' to dictate the contents of the response payload.
- Pagination is not resolved automatically; pass the returned pagination_token in subsequent requests to retrieve additional comment pages.
- To obtain video URLs from a specific channel, use [influencers-club/youtube-creator-posts](/apis/influencers-club/youtube-creator-posts).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.04 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/youtube-video-details.json`](../../../catalog/models/influencers-club/youtube-video-details.json) · Store page: https://www.sandbase.ai/model/influencers-club/youtube-video-details
