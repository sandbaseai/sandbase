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
  -d '{"model": "scrapecreators/youtube-video", "url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/youtube-video', {'url': 'https://www.youtube.com/watch?v=dQw4w9WgXcQ'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/youtube-video", {
  "url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/youtube-video", sandbase.Params{
	"url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/youtube-video` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | YouTube video or short URL.  |
| `language` | string |  | Preferred response language (mapped to Accept-Language header; not guaranteed due to YouTube localization behavior). 2 letter language code, ie 'en', 'es', 'fr' etc.  |

## Details

This API retrieves metadata, engagement statistics, media formats, and available caption track URLs for a specified YouTube video or Short. It requires a target video URL and accepts an optional two-letter language code to request localized content.

### Use cases

- Tracking view, like, and comment count metrics over time for performance analysis.
- Extracting timed text caption URLs to download multi-language subtitles for content translation.
- Retrieving video durations, chapters, and audience retention markers to identify key moments.
- Inspecting video stream formats, bitrates, and direct CDN URLs for media processing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/youtube-video" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | YouTube video or short URL. |
| `language` | string | No | Preferred response language (mapped to Accept-Language header; not guaranteed due to YouTube localization behavior). 2 letter language code, ie 'en', 'es', 'fr' etc. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "aiDisclosure": null,
  "audioTracks": [],
  "captionTracks": [
    {
      "baseUrl": "https://www.youtube.com/api/timedtext?v=dQw4w9WgXcQ&ei=zg8ga-2SN8CTsfIPqJCV6AM&caps=asr&opi=112496729&exp=xpe&xoaf=5&xowf=1&hl=en&ip=0.0.0.0&ipbits=0&expire=...",
      "isTranslatable": true,
      "languageCode": "en",
      "name": {
        "simpleText": "English"
      },
      "trackName": "",
      "vssId": ".en"
    }
  ],
  "channel": {
    "handle": "RickAstleyYT",
    "id": "UCuAXFkgsw1L7xaCfnd5JJOw",
    "thumbnail": "https://yt3.ggpht.com/_ShEGOdg-t5YGJse14Ooq6FYBZqX_QSlhaTNjG06miYusm5lWm1UroLyVxnYtahADfRTVLtuVQ=s48-c-k-c0x00ffffff-no-rj",
    "title": "Rick Astley",
    "url": "https://www.youtube.com/@RickAstleyYT"
  },
  "chapters": [],
  "collaborators": [],
  "commentCountInt": 2400000,
  "commentCountText": "2.4M",
  "description": "The official video for “Never Gonna Give You Up” by Rick Astley. \n\nNever: The Autobiography 📚 OUT NOW! \nFollow this link to get your copy and listen to Rick’...",
  "descriptionCards": [
    {
      "channelId": null,
      "image": "https://yt3.googleusercontent.com/eC9DfRcYSk4FE-fvDCJSu_4xsKdVMKxwmFTYFZwP8OqB7R4TKxAjKoR-Kp1lXeRi2WddPFYulSte4eW-",
      "musicCredits": {
        "album": "Whenever You Need Somebody",
        "artist": "Rick Astley",
        "licensedToYouTubeBy": null,
        "rawText": "Song: Never Gonna Give You Up (7\" Mix)\n\nArtist: Rick Astley\n\nAlbum: Whenever You Need Somebody\n\nWriters: Pete Waterman, Mike Stock, Matt Aitken",
        "song": "Never Gonna Give You Up (7\" Mix)",
        "writers": "Pete Waterman, Mike Stock, Matt Aitken"
      },
      "playlistId": null,
      "secondarySubtitle": "Whenever You Need Somebody",
      "section": "Music",
      "subtitle": "Rick Astley",
      "title": "Never Gonna Give You Up (7\" Mix)",
      "videoId": null
    }
  ],
  "descriptionLinks": [
    "https://www.youtube.com/hashtag/rickastleynever"
  ],
  "downloadOptions": {
    "dashManifestUrl": null,
    "expiresInSeconds": "21540",
    "formats": [
      {
        "approxDurationMs": "213089",
        "audioChannels": 2,
        "audioQuality": "AUDIO_QUALITY_LOW",
        "audioSampleRate": "44100",
        "bitrate": 444226,
        "cdnUrl": "https://rr3---sn-nx5e6nle.googlevideo.com/videoplayback?expire=1797284910&ei=zg8ga-2SN8CTsfIPqJCV6AM&ip=165.140.26.39&id=o-AK5GWvM0qXRMZkaABlrOa6kxm_92gFfKcF...",
        "codecs": "avc1.42001E, mp4a.40.2",
        "expiresAt": "2026-12-14T21:48:30.000Z",
        "fps": 25,
        "hasAudio": true,
        "hasVideo": true,
        "height": 360,
        "itag": 18,
        "mimeType": "video/mp4; codecs=\"avc1.42001E, mp4a.40.2\"",
        "projectionType": "RECTANGULAR",
        "quality": "medium",
        "qualityLabel": "360p",
        "requiresSignatureDecipher": true,
        "signatureCipher": {
          "expiresAt": "2026-12-14T21:48:30.000Z",
          "signature": "AE0s2JYwRQIhAIWz1PhmAvrZCIrTbHjAb0RWFyaaT6f51-segRmjZhFrAiBOy8eEnnl-ZVfJIhcxBrXNEB6yqztAvRdyKUuWtE5FHA==A==",
          "signatureParameter": "sig",
          "url": "https://rr3---sn-nx5e6nle.googlevideo.com/videoplayback?expire=1797284910&ei=zg8ga-2SN8CTsfIPqJCV6AM&ip=165.140.26.39&id=o-AK5GWvM0qXRMZkaABlrOa6kxm_92gFfKcF..."
        },
        "url": null,
        "width": 640
      }
    ],
    "hlsManifestUrl": null,
    "note": "These are YouTube's muxed audio+video formats when exposed. Links can expire, and some videos may only expose signature-ciphered URLs."
  },
  "durationFormatted": "00:03:34",
  "durationMs": 214000,
  "genre": "Music",
  "id": "dQw4w9WgXcQ",
  "isMadeWithAI": false,
  "isPaidPromotion": false,
  "keywords": [
    "rick astley"
  ],
  "likeCountInt": 19540856,
  "likeCountText": "19540856",
  "most_replayed": {
    "markers": [
      {
        "durationMillis": 2140,
        "intensityScoreNormalized": 1,
        "startMillis": 0
      }
    ],
    "ranges": [
      {
        "decorationTimeMillis": 2140,
        "label": "Most replayed",
        "visibleTimeRangeEndMillis": 6420,
        "visibleTimeRangeStartMillis": 0
      }
    ]
  },
  "ownerByline": {
    "badges": [
      {
        "label": "Official Artist Channel",
        "style": "BADGE_STYLE_TYPE_VERIFIED_ARTIST"
      }
    ],
    "channelId": "UCuAXFkgsw1L7xaCfnd5JJOw",
    "name": "Rick Astley",
    "subscriberCountText": "4.57M subscribers",
    "url": "https://www.youtube.com/channel/UCuAXFkgsw1L7xaCfnd5JJOw"
  },
  "publishDate": "2009-10-24T23:57:33-07:00",
  "publishDateText": "Oct 24, 2009",
  "storyboardSpec": "https://i.ytimg.com/sb/dQw4w9WgXcQ/storyboard3_L$L/$N.jpg?sqp=-oaymwENSDfyq4qpAwVwAcABBqLzl_8DBgjXxPfBBg==|48#27#100#10#10#0#default#rs$AOn4CLDgtWGAnaqZZSEHs...",
  "success": true,
  "thumbnail": "https://img.youtube.com/vi/dQw4w9WgXcQ/maxresdefault.jpg",
  "title": "Rick Astley - Never Gonna Give You Up (Official Video) (4K Remaster)",
  "type": "video",
  "uploader": {
    "author": "Rick Astley",
    "channelId": "UCuAXFkgsw1L7xaCfnd5JJOw",
    "url": "http://www.youtube.com/@RickAstleyYT"
  },
  "viewCountInt": 1846795525,
  "viewCountText": "1,846,795,525",
  "watchNextVideos": [
    {
      "channel": {
        "handle": "ChristmasAura-w2m",
        "id": "UCsxows30Euj0Ri7dzyj01IQ",
        "title": "Christmas Aura",
        "url": "https://www.youtube.com/@ChristmasAura-w2m"
      },
      "id": "iI2OLsmO8n0",
      "lengthInSeconds": 11877,
      "lengthText": "3:17:57",
      "publishDate": null,
      "publishDateText": "2w ago",
      "publishedTime": null,
      "publishedTimeText": "2w ago",
      "thumbnail": "https://i.ytimg.com/vi/iI2OLsmO8n0/hqdefault.jpg?sqp=-oaymwEmCKgBEF5IWvKriqkDGQgBFQAAiEIYAdgBAeIBCggYEAIYBjgBQAE=&rs=AOn4CLCyeiveq1IKuifiNIge7HAbJpmucQ",
      "title": "🎅 Top Christmas Songs 2027 🎄 Best Christmas Music Playlist | Merry Christmas & Holiday Hits",
      "videoUrl": "https://www.youtube.com/watch?v=iI2OLsmO8n0",
      "viewCountInt": 10000,
      "viewCountText": "10K"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | The unique YouTube video identifier string. |
| `title` | The full title of the video. |
| `durationMs` | The total length of the video in milliseconds. |
| `viewCountInt` | The total number of views represented as an integer. |
| `likeCountInt` | The total number of likes represented as an integer. |
| `publishDate` | The publication date and time formatted as an ISO 8601 string. |
| `captionTracks[].baseUrl` | The direct URL to download the subtitle or closed caption track in timed text format. |
| `channel.id` | The unique YouTube channel identifier of the video creator. |
| `downloadOptions.formats[].cdnUrl` | The direct Google Video playback CDN link for the given resolution and encoding format. |

### Notes

- The `url` parameter accepts both standard watch URLs (`https://www.youtube.com/watch?v=...`) and YouTube Shorts URLs.
- Caption track URLs are provided in `captionTracks`, but raw transcript text is not returned directly in the response payload.
- To extract discussion threads or explore more uploads from the creator, use [scrapecreators/youtube-video-comments](/apis/scrapecreators/youtube-video-comments) and [scrapecreators/youtube-channel-videos](/apis/scrapecreators/youtube-channel-videos).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/youtube-video.json`](../../../catalog/models/scrapecreators/youtube-video.json) · Store page: https://www.sandbase.ai/model/scrapecreators/youtube-video
