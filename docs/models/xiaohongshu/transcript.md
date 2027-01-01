# Xiaohongshu Video Transcript API: pricing, parameters and code examples

`xiaohongshu/transcript` · data API · Xiaohongshu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/xiaohongshu.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=xiaohongshu%2Ftranscript#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Get transcripts and structured text analysis from Xiaohongshu video notes using a note link or identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=xiaohongshu%2Ftranscript#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=xiaohongshu%2Ftranscript#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xiaohongshu/transcript", "url": "https://www.xiaohongshu.com/explore/6b0e984c000000003400da12?xsec_token=YBgSdQG_tDze3krpuWIlfZVOkOgXudAQYuv33TqOd5pDA="}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xiaohongshu/transcript', {'url': 'https://www.xiaohongshu.com/explore/6b0e984c000000003400da12?xsec_token=YBgSdQG_tDze3krpuWIlfZVOkOgXudAQYuv33TqOd5pDA='})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("xiaohongshu/transcript", {
  "url": "https://www.xiaohongshu.com/explore/6b0e984c000000003400da12?xsec_token=YBgSdQG_tDze3krpuWIlfZVOkOgXudAQYuv33TqOd5pDA="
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
	result, err := c.Run(ctx, "xiaohongshu/transcript", sandbase.Params{
		"url": "https://www.xiaohongshu.com/explore/6b0e984c000000003400da12?xsec_token=YBgSdQG_tDze3krpuWIlfZVOkOgXudAQYuv33TqOd5pDA=",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/xiaohongshu/transcript` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The video note: a note link (/explore/<note ID> or /discovery/item/<note ID>), a Xiaohongshu share link, or the 24-character note ID. Use the full link and keep its xsec_token: links from user_posts carry it. Without…  |
| `preset` | string |  | Runs one extra step on the transcript and puts the result in the row's postprocess object. Pick one of summary (a summary plus up to five key points), quotes (verbatim lines, each with its start time in seconds),…  |
| `extract` | string |  | Pulls the fields you name out of the transcript: an array of 1 to 10 entries, each name or name: what to extract. Names must start with a lowercase letter and contain only lowercase letters, digits and underscores.…  |

## Details

This endpoint retrieves captions or audio transcripts from Xiaohongshu video notes. Input a note URL, share link, or note ID, ideally with the associated xsec_token parameter. Optional parameters allow extracting custom structured fields or generating summaries, timestamped quotes, chapters, and selling points.

### Use cases

- Extract spoken dialogue and subtitles from video notes for keyword monitoring.
- Summarize long product reviews into core takeaways and key points.
- Identify products and sales pitches highlighted across influencer video posts.
- Generate timestamped quotes and chapter outlines for video content navigation.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xiaohongshu/transcript" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.xiaohongshu.com/explore/6aa7a3f600000000110335f8?xsec_token=YByFNzoKupps8B3qI774Gx7XGxfHpq4QWEvxU4zsD8454%3D"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The video note: a note link (/explore/<note ID> or /discovery/item/<note ID>), a Xiaohongshu share link, or the 24-character note ID. Use the full link and keep its xsec_token: links from user_posts carry it. Without it, a note that needs a login to view usually returns 422 xsec_token_required, which is not charged: pass the link that user_posts returned for the note instead. |
| `extract` | string | No | Pulls the fields you name out of the transcript: an array of 1 to 10 entries, each name or name: what to extract. Names must start with a lowercase letter and contain only lowercase letters, digits and underscores. Values come back in the row's postprocess.result.fields; a field the transcript doesn't mention is null. Costs an extra $0.004 per transcript ($4 per 1,000), charged only when the step succeeds, not when it fails, every field is null, the transcript exceeds 20,000 characters, or your balance can't cover the extra. Either way, the transcript is returned and billed at its normal price. Pass extract or preset, not both. |
| `preset` | string | No | Runs one extra step on the transcript and puts the result in the row's postprocess object. Pick one of summary (a summary plus up to five key points), quotes (verbatim lines, each with its start time in seconds), selling_points (products mentioned, with their selling points, price or offer, and call to action) or chapters (chapters with start time, title and summary). summary, quotes and selling_points cost an extra $0.002 per transcript ($2 per 1,000); chapters costs an extra $0.004 ($4 per 1,000). The extra is charged only when the step succeeds, not when it fails, finds nothing, the transcript exceeds 20,000 characters, or your balance can't cover the extra. Either way, the transcript is returned and billed at its normal price. Pass preset or extract, not both. |

### Notes

- Provide the full URL including the xsec_token parameter to avoid access errors on notes that require a login.
- Image notes and silent videos return false for has_transcript along with a reason of not_video or no_speech.
- Provide either extract or preset for postprocessing analysis, but do not include both in the same request.
- Notes that do not exist or are no longer visible return an empty response with empty_reason set to note_unavailable.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xiaohongshu/transcript.json`](../../../catalog/models/xiaohongshu/transcript.json) · Store page: https://www.sandbase.ai/model/xiaohongshu/transcript
