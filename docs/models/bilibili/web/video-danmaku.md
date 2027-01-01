# Bilibili Video Danmaku API (bilibili/web/video-danmaku): pricing, parameters and code examples

`bilibili/web/video-danmaku` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fweb%2Fvideo-danmaku#inspect)

**Price:** $0.001 per call · **Modes:** sync

Returns timed on-screen danmaku comments for a specified Bilibili video in XML format using the video content identifier (cid).

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fvideo-danmaku#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fvideo-danmaku#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/web/video-danmaku", "cid": "1639235405"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/web/video-danmaku', {'cid': '1639235405'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/web/video-danmaku", {
  "cid": "1639235405"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "bilibili/web/video-danmaku", sandbase.Params{
		"cid": "1639235405",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/web/video-danmaku` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cid` | string | yes | Video cid  |

## Details

Look up timed danmaku (bullet comments) for any Bilibili video part by providing its `cid`.

### Use cases

- Analyze audience sentiment and real-time reactions across specific video timestamps.
- Archive bullet comments alongside video content for offline playback or research.
- Detect high-engagement video moments where danmaku density peaks.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/web/video-danmaku" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cid": "1639235405"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cid` | string | Yes | Video cid |

### Notes

- Requires the video `cid` (content ID), which represents a specific video part or episode.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [Bilibili Streaming Areas](all-live-areas.md): Returns the complete list of streaming broadcast areas and categories on Bilibili.
- [Bilibili BV to AID Converter](bv-to-aid.md): Converts a Bilibili BV identifier to its corresponding numeric AID value.
- [Bilibili User Collection Folders](collect-folders.md): Returns the collection folders owned by a specific Bilibili user.

---
Machine-readable: [`catalog/models/bilibili/web/video-danmaku.json`](../../../../catalog/models/bilibili/web/video-danmaku.json) · Store page: https://www.sandbase.ai/model/bilibili/web/video-danmaku
