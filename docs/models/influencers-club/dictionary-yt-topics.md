# Influencers.club Dictionary Yt Topics API: pricing, parameters and code examples

`influencers-club/dictionary-yt-topics` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.001 per call · **Modes:** sync

Youtube Topics.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/dictionary-yt-topics"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/dictionary-yt-topics', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/dictionary-yt-topics", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/dictionary-yt-topics", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/influencers-club/dictionary-yt-topics` with the body above minus `model`.

## Details

The Influencers.club Dictionary Yt Topics API returns a standard taxonomy of YouTube topic classifications and their associated sub-topics. It does not require any request parameters or body to retrieve the full list. Use this endpoint to look up valid YouTube categories for filtering and discovery workflows.

### Use cases

- Populate dropdown menus for YouTube creator search filters based on official topic categories.
- Map internal content categories to recognized YouTube topic and sub-topic taxonomies.
- Validate topic and sub-topic input values prior to querying creator search APIs.
- Group creators into high-level content verticals such as Gaming, Lifestyle, or Entertainment.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/dictionary-yt-topics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "filter": "youtube_topics",
    "sub_topic_details": [
      "Action game"
    ],
    "topic_details": "Gaming"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[]` | An array of topic group objects containing primary categories and their nested sub-topics. |
| `[].topic_details` | The primary high-level YouTube topic name, such as Gaming, Lifestyle, or Entertainment. |
| `[].sub_topic_details` | A list of sub-topic names associated with the primary topic category. |
| `[].sub_topic_details[]` | A specific sub-topic string classification, such as Action game or Fitness. |

### Notes

- The request takes an empty JSON object `{}` and requires no parameters.
- Returns a static array of topic groups; if no data matches or is available, an empty array is returned.
- For related taxonomy lookups, see [influencers-club/dictionary-niche](/apis/influencers-club/dictionary-niche) and [influencers-club/dictionary-sub-niche](/apis/influencers-club/dictionary-sub-niche).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/dictionary-yt-topics.json`](../../../catalog/models/influencers-club/dictionary-yt-topics.json) · Store page: https://www.sandbase.ai/model/influencers-club/dictionary-yt-topics
