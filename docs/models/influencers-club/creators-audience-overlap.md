# Influencers.club Creators Audience Overlap API: pricing, parameters and code examples

`influencers-club/creators-audience-overlap` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.5 per call · **Modes:** sync

Audience Overlap.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.5)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/creators-audience-overlap", "platform": "instagram", "creators": ["[]"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/creators-audience-overlap', {'platform': 'instagram', 'creators': ['[]']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/creators-audience-overlap", {
  "platform": "instagram",
  "creators": [
    "[]"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/creators-audience-overlap", sandbase.Params{
	"platform": "instagram",
	"creators": []any{"[]"},
})
```

Same call via the path form: `POST /v1/api/influencers-club/creators-audience-overlap` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `creators` | array | yes | Creators.  |
| `platform` | string | yes | Platform.  |

## Details

Complete upstream JSON response; pagination is explicit and optional fields may be absent or null.

### When to use

Audience Overlap. One upstream call, 250 Firecrawl credits per call. Pagination is explicit; no automatic enrichment or follow-up calls. Reference: https://docs.influencers.club/openapi/audience-overlap/public_v1_creators_audience_overlap_create

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/creators-audience-overlap" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform": "instagram", "creators": ["[]"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `platform` | string | Yes | Platform. |
| `creators` | array<string> | Yes | Creators. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "basics": {
    "total_followers": 8119164,
    "total_unique_followers": 6933271
  },
  "details": [
    {
      "followers": 2816855,
      "overlapping_percentage": 0.420999,
      "unique_percentage": 0.579001,
      "username": "unboxtherapy",
      "user_id": "30588147"
    }
  ],
  "status": true,
  "success": true
}
```

### Notes

- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.5 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/creators-audience-overlap.json`](../../../catalog/models/influencers-club/creators-audience-overlap.json) · Store page: https://www.sandbase.ai/model/influencers-club/creators-audience-overlap
