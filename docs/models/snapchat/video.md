# Snapchat Spotlight Video Details API (snapchat/video): pricing, parameters and code examples

`snapchat/video` · data API · Snapchat · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/snapchat.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=snapchat%2Fvideo#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Look up metadata, media links, and engagement metrics for a public Snapchat Spotlight video using its URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=snapchat%2Fvideo#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=snapchat%2Fvideo#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "snapchat/video", "url": "https://www.snapchat.com/spotlight/W7_EDlXWTBiXAEEniNoMPwAAYdW94bXd5dmF5AYv9OiSkAYv9OiP4AAAAAQ"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('snapchat/video', {'url': 'https://www.snapchat.com/spotlight/W7_EDlXWTBiXAEEniNoMPwAAYdW94bXd5dmF5AYv9OiSkAYv9OiP4AAAAAQ'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("snapchat/video", {
  "url": "https://www.snapchat.com/spotlight/W7_EDlXWTBiXAEEniNoMPwAAYdW94bXd5dmF5AYv9OiSkAYv9OiP4AAAAAQ"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "snapchat/video", sandbase.Params{
		"url": "https://www.snapchat.com/spotlight/W7_EDlXWTBiXAEEniNoMPwAAYdW94bXd5dmF5AYv9OiSkAYv9OiP4AAAAAQ",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/snapchat/video` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the exact Spotlight video URL required for the video action. Dedicated video endpoints do not accept profile or add/ links as substitutes. On profile-oriented actions, full URLs serve only as a fallback input…  |
| `spotlight_url` | string |  | Provides a secondary compatibility input for the video action that takes lower precedence than url. Standard public video requests should populate url directly.  |

## Details

This endpoint returns information about a specific Snapchat Spotlight video, including creator details, view metrics, and captions. It requires a direct Spotlight URL to fetch the data. An alternate fallback URL parameter is also accepted.

### Use cases

- Track view counts and share metrics for specific Spotlight posts over time.
- Extract captions and hashtags to analyze trending topics on Spotlight.
- Retrieve direct media and thumbnail URLs for content indexing.
- Monitor post timestamps and video durations across creator accounts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/snapchat/video" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.snapchat.com/spotlight/W7_EDlXWTBiXAEEniNoMPwAAYdW94bXd5dmF5AYv9OiSkAYv9OiP4AAAAAQ"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies the exact Spotlight video URL required for the video action. Dedicated video endpoints do not accept profile or add/ links as substitutes. On profile-oriented actions, full URLs serve only as a fallback input to parse the creator username. |
| `spotlight_url` | string | No | Provides a secondary compatibility input for the video action that takes lower precedence than url. Standard public video requests should populate url directly. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "video",
  "platform": "snapchat",
  "results": {
    "author_avatar_url": "https://cf-st.sc-cdn.net/aps/bolt/aHR0cHM6Ly9jZi1zdC5zYy1jZG4ubmV0L2QvSVJNZTI2UUxTWVF4MjljZ1c2VVpoP2JvPUVna3lBUVJJQWxBWllBRSUzRCZ1Yz0yNQ._RS0,640_FMjpeg",
    "author_name": "Mike Tyson",
    "author_url": "https://www.snapchat.com/@miketyson",
    "duration_ms": 16000,
    "hashtags": [
      "#birdvideos"
    ],
    "id": "W7_EDlXWTBiXAEEniNoMPwAAYdW94bXd5dmF5AYv9OiSkAYv9OiP4AAAAAQ",
    "media_url": "https://cf-st.sc-cdn.net/d/9I7Kkrsd2CA9Jb6iCshQ0.27.IRZXSOY?mo=Gn0aCTIBBEgCUC5gAVCiAVoQU3BvdGxpZ2h0U2hhcmluZ6IBVggbEkUKQwjFon8gATCcBDjAB0ABSi4KKfIBhgGUAYEBqQ...",
    "platform": "snapchat",
    "posted_at": "2023-11-23T17:28:47.864000+00:00",
    "share_count": 1376,
    "text": "Watching my birds fly #pigeons #birds #birdvideos #miketyson",
    "thumbnail_url": "https://cf-st.sc-cdn.net/d/9I7Kkrsd2CA9Jb6iCshQ0.256.IRZXSOY?mo=GkYaCTIBBEgCUC5gAVCgAVoQRGZMYXJnZVRodW1ibmFpbKIBEAiAAiILEgAqB0lSWlhTT1miARAImgoiCxIAKgdJUlpYU...",
    "url": "https://www.snapchat.com/spotlight/W7_EDlXWTBiXAEEniNoMPwAAYdW94bXd5dmF5AYv9OiSkAYv9OiP4AAAAAQ",
    "username": "miketyson",
    "view_count": 3136800
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique identifier of the Spotlight video. |
| `results.author_name` | Display name of the video creator. |
| `results.username` | Account handle of the video creator. |
| `results.text` | Caption text associated with the video. |
| `results.hashtags[]` | Hashtags tagged in the video caption. |
| `results.duration_ms` | Video length measured in milliseconds. |
| `results.view_count` | Total number of views recorded on the video. |
| `results.share_count` | Total number of times the video has been shared. |
| `results.media_url` | Direct URL to the video media asset. |
| `results.posted_at` | ISO 8601 timestamp representing when the video was posted. |

### Notes

- The input must be a direct Spotlight video link rather than a profile link or standard user story.
- If both parameters are supplied, the url field takes priority over spotlight_url.
- Media and thumbnail links point to content delivery network assets that may expire over time.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/snapchat/video.json`](../../../catalog/models/snapchat/video.json) · Store page: https://www.sandbase.ai/model/snapchat/video
