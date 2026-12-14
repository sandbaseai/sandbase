# Upspring Ads Similar API: pricing, parameters and code examples

`upspring/ads-similar` · data API · Upspring · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use to find ads creatively like one ad, from the same brand and from its competitors.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upspring/ads-similar", "id": "c481a135e07a"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upspring/ads-similar', {'id': 'c481a135e07a'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("upspring/ads-similar", {
  "id": "c481a135e07a"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "upspring/ads-similar", sandbase.Params{
	"id": "c481a135e07a",
})
```

Same call via the path form: `POST /v1/api/upspring/ads-similar` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Ad id from an ads/search, ads/browse or ads/similar row.  |
| `include` | string |  | Deprecated: descriptors is accepted but returns nothing extra.  |

## Details

The Upspring Ads Similar endpoint retrieves creative matches for a given ad ID. It returns two collections of matching creatives: one from the same advertiser and one from competitors across the same industry vertical. Each result includes advertiser metadata, visual and conceptual summaries, hook text, and a similarity score.

### Use cases

- Identify creative iterations and visual variations run by the same brand.
- Benchmark competitor ad strategies and hooks within the same vertical against a specific creative.
- Discover competing brands in an industry that employ similar promotional angles.
- Track active and inactive creative concepts related to a top-performing ad.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upspring/ads-similar" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "c481a135e07a"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Ad id from an ads/search, ads/browse or ads/similar row. |
| `include` | string | No | Deprecated: descriptors is accepted but returns nothing extra. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "same_brand": [
      {
        "advertiser": {
          "id": "101077004856501",
          "name": "Poppi"
        },
        "hook_text": "Soda's Back, but Better",
        "id": "f254e78e09fa",
        "is_active": false,
        "one_line": "A graphic presents Poppi prebiotic soda.",
        "similarity": 0.9754388027023917,
        "started_at": "2026-10-09T07:00:00.000Z"
      }
    ],
    "same_vertical": [
      {
        "advertiser": {
          "id": "162352551085006",
          "name": "Olipop"
        },
        "hook_text": "You could drink a lot of Poppi for 9 grams of fiber, or just one Olipop.",
        "id": "0866dfd1f110",
        "is_active": false,
        "one_line": "Olipop · a direct comparison ad · positions itself as a superior, healthier soda alternative by highlighting its higher fiber content against a competitor.",
        "similarity": 0.7498165229025093,
        "started_at": "2026-04-28T07:00:00.000Z"
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.same_brand[]` | List of creatives from the same advertiser that most closely match the target ad. |
| `data.same_brand[].advertiser.id` | Unique numeric string identifier for the advertiser. |
| `data.same_brand[].advertiser.name` | Display name of the advertiser. |
| `data.same_brand[].id` | Unique alphanumeric string identifier of the matching ad. |
| `data.same_brand[].similarity` | Similarity metric represented as a floating-point score between 0 and 1, with higher values indicating closer creative alignment. |
| `data.same_brand[].is_active` | Boolean flag indicating whether the ad is currently active. |
| `data.same_brand[].started_at` | ISO 8601 UTC timestamp recording when the ad first ran. |
| `data.same_brand[].hook_text` | Main headline or opening hook text extracted from the creative, or null if absent. |
| `data.same_brand[].one_line` | A brief single-sentence description of the ad's visual layout and messaging approach. |
| `data.same_vertical[]` | List of similar creatives run by other advertisers within the same market vertical. |

### Notes

- Requires a valid ad ID string, which can be acquired from [upspring/ads-search](/apis/upspring/ads-search) or [upspring/ads-browse](/apis/upspring/ads-browse).
- The request parameter `include` is deprecated; setting it to `descriptors` returns no additional fields.
- Results in both `same_brand` and `same_vertical` arrays are ranked in descending order by the `similarity` score.
- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/ads-similar.json`](../../../catalog/models/upspring/ads-similar.json) · Store page: https://www.sandbase.ai/model/upspring/ads-similar
