# WeChat Channels Video Share URL API (wechat-channels/video-share-url): pricing, parameters and code examples

`wechat-channels/video-share-url` · data API · WeChat Channels · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/wechat-channels.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=wechat-channels%2Fvideo-share-url#inspect)

**Price:** $0.028571 per call · **Modes:** sync

Generates a share link for a WeChat Channels video identified by objectId. Use it to share a known Channels video or obtain its link for a subsequent lookup.

## Pricing

- **$0.028571 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=wechat-channels%2Fvideo-share-url#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=wechat-channels%2Fvideo-share-url#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wechat-channels/video-share-url", "objectId": "14941130915890399732"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wechat-channels/video-share-url', {'objectId': '14941130915890399732'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("wechat-channels/video-share-url", {
  "objectId": "14941130915890399732"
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
	result, err := c.Run(ctx, "wechat-channels/video-share-url", sandbase.Params{
		"objectId": "14941130915890399732",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/wechat-channels/video-share-url` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `objectId` | string | yes | WeChat Channels video objectId as a numeric string of up to 32 digits.  |

## Details

Returns a share link for a WeChat Channels video. It needs the video's `objectId`, a numeric string of up to 32 digits.

### Use cases

- Build a shareable link for a Channels video when you only store its `objectId`.
- Add a clickable video link to a report or dashboard that tracks Channels content.
- Check that an `objectId` resolves to a share link before you run other lookups on it.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wechat-channels/video-share-url" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"objectId": "14941130915890399732"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `objectId` | string | Yes | WeChat Channels video objectId as a numeric string of up to 32 digits. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "baseResponse": {
    "errMsg": {
      "pbRequestMsgInfo": null,
      "string": ""
    },
    "pbRequestMsgInfo": null,
    "ret": 0
  },
  "debug_id": "0d40f417",
  "debug_info": "gAAAAABq6ZEtz42gcdCDHhDLWar9xy2VgLbbYPFgPXOAEtdZkXrXcdwRuKMG5f15jimcUeQld7nEBFAJ…",
  "feedH5Url": "https://weixin.qq.com/sph/Aci4tPzBEf",
  "pbRequestMsgInfo": null,
  "urlList": [
    {
      "feedH5Url": "https://weixin.qq.com/sph/Aci4tPzBEf",
      "objectId": 14941130915890399732,
      "pbRequestMsgInfo": null
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `feedH5Url` | The share link for the video. It is a `weixin.qq.com/sph/` URL. The same value appears in `urlList[].feedH5Url`. |
| `urlList[].feedH5Url` | Share link for each requested video. The list holds one entry for the `objectId` you sent. |
| `urlList[].objectId` | The video `objectId` that the link belongs to. It comes back as a number here, so large values may lose precision in some JSON parsers. |
| `baseResponse.ret` | Status code of the call. The sample returns `0`. |
| `baseResponse.errMsg.string` | Error message text. It is an empty string in the sample response. |
| `debug_id / debug_info` | Debug values attached to the response. You do not need them to use the link. |

### Notes

- Send `objectId` as a string, as in the request example. Read `urlList[].objectId` with a big-number safe parser, or match on the string you sent.
- A newer version of this endpoint is available as [WeChat Channels Video Share URL](v2/video-share-url.md).
- To get video details for the same `objectId`, call [WeChat Channels Video Detail](v2/video-detail.md).

### Pricing

$0.028571 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wechat-channels/video-share-url.json`](../../../catalog/models/wechat-channels/video-share-url.json) · Store page: https://www.sandbase.ai/model/wechat-channels/video-share-url
