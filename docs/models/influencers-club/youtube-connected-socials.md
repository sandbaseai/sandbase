# Influencers.club Youtube Connected Socials API: pricing, parameters and code examples

`influencers-club/youtube-connected-socials` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.25 per call · **Modes:** sync

Connected Socials.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.25)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/youtube-connected-socials", "url": "https://www.instagram.com/mkbhd"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/youtube-connected-socials', {'url': 'https://www.instagram.com/mkbhd'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/youtube-connected-socials", {
  "url": "https://www.instagram.com/mkbhd"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/youtube-connected-socials", sandbase.Params{
	"url": "https://www.instagram.com/mkbhd",
})
```

Same call via the path form: `POST /v1/api/influencers-club/youtube-connected-socials` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical YouTube profile URL, such as https://www.youtube.com/@mkbhd. Short links are unsupported.  |

## Details

Complete upstream JSON response; pagination is explicit and optional fields may be absent or null.

### When to use

Connected Socials. One upstream call, 125 Firecrawl credits per call. Pagination is explicit; no automatic enrichment or follow-up calls. Reference: https://docs.influencers.club/openapi/connected-socials/public_v1_creators_socials_create Platform is fixed to YouTube; pass the canonical YouTube profile URL as url.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/youtube-connected-socials" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.instagram.com/mkbhd"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical YouTube profile URL, such as https://www.youtube.com/@mkbhd. Short links are unsupported. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": [],
  "response_meta": {}
}
```

### Notes

- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.25 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/youtube-connected-socials.json`](../../../catalog/models/influencers-club/youtube-connected-socials.json) · Store page: https://www.sandbase.ai/model/influencers-club/youtube-connected-socials
