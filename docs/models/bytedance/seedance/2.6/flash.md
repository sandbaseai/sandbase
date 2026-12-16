# Seedance 2.6 Flash API: pricing, parameters and code examples

`bytedance/seedance/2.6/flash` · video generation model · Bytedance · callable with one SandBase API key from curl, Python, TypeScript and Go.

Seedance 2.6 Flash is the faster, lower-cost tier of ByteDance's Seedance 2.6 video model. It is announced with text-to-video, first/last-frame image-to-video, reference-to-video, video edit and video extend at 720p and 1080p for 4-30 second clips. The public API and pricing have not been announced yet; specifications and pricing will be confirmed at launch.

## Pricing

- Price not published.

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bytedance/seedance/2.6/flash", "prompt": "A red fox runs through a snowy forest at sunrise, cinematic tracking shot"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bytedance/seedance/2.6/flash', {'prompt': 'A red fox runs through a snowy forest at sunrise, cinematic tracking shot'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bytedance/seedance/2.6/flash", {
  "prompt": "A red fox runs through a snowy forest at sunrise, cinematic tracking shot"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bytedance/seedance/2.6/flash", sandbase.Params{
	"prompt": "A red fox runs through a snowy forest at sunrise, cinematic tracking shot",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `image` | string |  | Optional start image URL.  |
| `prompt` | string | yes | Text prompt for the generated video.  |

---
Machine-readable: [`catalog/models/bytedance/seedance/2.6/flash.json`](../../../../../catalog/models/bytedance/seedance/2.6/flash.json) · Store page: https://www.sandbase.ai/model/bytedance/seedance/2.6/flash
