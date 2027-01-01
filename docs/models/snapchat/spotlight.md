# Snapchat Spotlight Video Details API (snapchat/spotlight): pricing, parameters and code examples

`snapchat/spotlight` · data API · Snapchat · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/snapchat.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=snapchat%2Fspotlight#inspect)

**Price:** variable (reference: $0.0012) · **Modes:** sync

Get metadata, engagement statistics, and media links for a public Snapchat Spotlight post using its URL or video identifier.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.0012**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=snapchat%2Fspotlight#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=snapchat%2Fspotlight#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "snapchat/spotlight", "url": "https://www.snapchat.com/@nba/spotlight/W7_EDlXWTBiXAEEniNoMPwAAYY3VxcnZ3eGVsAaKcFpVUAaKcFho4AAAAAA"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('snapchat/spotlight', {'url': 'https://www.snapchat.com/@nba/spotlight/W7_EDlXWTBiXAEEniNoMPwAAYY3VxcnZ3eGVsAaKcFpVUAaKcFho4AAAAAA'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("snapchat/spotlight", {
  "url": "https://www.snapchat.com/@nba/spotlight/W7_EDlXWTBiXAEEniNoMPwAAYY3VxcnZ3eGVsAaKcFpVUAaKcFho4AAAAAA"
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
	result, err := c.Run(ctx, "snapchat/spotlight", sandbase.Params{
		"url": "https://www.snapchat.com/@nba/spotlight/W7_EDlXWTBiXAEEniNoMPwAAYY3VxcnZ3eGVsAaKcFpVUAaKcFho4AAAAAA",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/snapchat/spotlight` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Snapchat Spotlight URL, e.g. https://www.snapchat.com/spotlight/<id> or https://www.snapchat.com/@<user>/spotlight/<id>. The bare Spotlight id also works.  |

## Details

This endpoint retrieves information for public Snapchat Spotlight videos. It returns engagement counts, creator details, post timestamps, video dimensions, thumbnails, and direct video URLs. Queries require a full Spotlight URL or a bare Spotlight post ID.

### Use cases

- Track view, like, and share metrics across public Spotlight clips.
- Extract direct video and thumbnail links for media archival.
- Monitor sports and creator highlights across public Snapchat accounts.
- Analyze video caption text and hashtags for social trend research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/snapchat/spotlight" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.snapchat.com/@nba/spotlight/W7_EDlXWTBiXAEEniNoMPwAAYY3VxcnZ3eGVsAaKcFpVUAaKcFho4AAAAAA"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Snapchat Spotlight URL, e.g. https://www.snapchat.com/spotlight/<id> or https://www.snapchat.com/@<user>/spotlight/<id>. The bare Spotlight id also works. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "items": [
      {
        "author": "nba",
        "authorName": "NBA",
        "authorUrl": "https://www.snapchat.com/@nba",
        "comments": 0,
        "createdUtc": 1797915023,
        "description": "In a stunning display of court vision, Nikola Jokić delivers a perfect no-look pass to Jalen Hurts for a dunk. This highlight captures the magic of elite bas...",
        "durationMs": 8000,
        "height": 960,
        "id": "W7_EDlXWTBiXAEEniNoMPwAAYY3VxcnZ3eGVsAaKcFpVUAaKcFho4AAAAAA",
        "image": "https://cf-st.sc-cdn.net/d/QJDUhrXpSQE1vQhmvomCI.256.IRZXSOY?mo=GlAaCzIBBEgCUC5gAWgNUKABWhBEZkxhcmdlVGh1bWJuYWlsogEUCIACIg8KAmgNEgAqB0lSWlhTT1miARQImgoiDwoCa...",
        "likes": 219,
        "shares": 3,
        "title": "He makes it look so easy 👏🔥 #NBA",
        "url": "https://www.snapchat.com/spotlight/W7_EDlXWTBiXAEEniNoMPwAAYY3VxcnZ3eGVsAaKcFpVUAaKcFho4AAAAAA",
        "videoUrl": "https://cf-st.sc-cdn.net/d/QJDUhrXpSQE1vQhmvomCI.27.IRZXSOY?mo=GmQaCzIBBEgCUC5gAWgNUKIBWhBTcG90bGlnaHRTaGFyaW5nogE7CBsSJgokCMrKWyABMJwEOMAHQAFKDwoKmAFbX1tMVl...",
        "views": 9622,
        "width": 540
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Boolean indicating whether the requested video was located. |
| `data.items[].id` | Unique identifier for the Spotlight video. |
| `data.items[].author` | Snapchat username of the video creator. |
| `data.items[].title` | Headline or caption text assigned to the video. |
| `data.items[].views` | Total view count for the video. |
| `data.items[].likes` | Total like count for the video. |
| `data.items[].durationMs` | Total playback duration in milliseconds. |
| `data.items[].createdUtc` | Upload timestamp expressed in UTC seconds. |
| `data.items[].image` | URL pointing to the preview thumbnail image. |
| `data.items[].videoUrl` | Direct URL for streaming or downloading the video file. |

### Notes

- The url parameter accepts full Spotlight URLs with or without creator usernames, as well as bare Spotlight ID strings.
- The found field indicates whether the video exists and is publicly accessible.
- Video and thumbnail links point directly to public content delivery network URLs.

### Pricing

Billed at the data source's reported cost for the call, at most $0.0012 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/snapchat/spotlight.json`](../../../catalog/models/snapchat/spotlight.json) · Store page: https://www.sandbase.ai/model/snapchat/spotlight
