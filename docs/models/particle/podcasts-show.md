# Particle Podcasts Show API: pricing, parameters and code examples

`particle/podcasts-show` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use when a search or an episode record gave you a podcast id and the full show record is needed, including the publisher to go up to and the slug every other show capability takes.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-show", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-show', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-show", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-show", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-show` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `include` | string |  | Optional sections, comma-separated: related (five most related shows), recommended_guests (five bookable guests), recommended_sponsors (five prospective advertisers; premium-grade).  |
| `topic_limit` | number |  | How many aggregated topics to return; 0 for none.  |

## Details

One show, returned directly: title, slug, publisher, language, episode count, popularity, topics, format profile, and its bias and suitability tiers when analysed.

### When to use

Use when a search or an episode record gave you a podcast id and the full show record is needed, including the publisher to go up to and the slug every other show capability takes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-show" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `topic_limit` | number | No | How many aggregated topics to return; 0 for none. |
| `include` | string | No | Optional sections, comma-separated: related (five most related shows), recommended_guests (five bookable guests), recommended_sponsors (five prospective advertisers; premium-grade). |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "id": "<id>",
  "slug": "<slug>",
  "title": "<title>",
  "description": "<description>",
  "language": "<language>",
  "explicit": false,
  "episode_count": 0,
  "popularity": 0,
  "image_url": "<image_url>",
  "url": "<url>",
  "publisher": {},
  "topics": [],
  "speakers": [],
  "format": {},
  "bias": "<bias>",
  "political_context": "<political_context>",
  "suitability_tier": "<suitability_tier>",
  "match_quality": "<match_quality>",
  "related": [],
  "recommended_guests": [],
  "recommended_sponsors": []
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-show.json`](../../../catalog/models/particle/podcasts-show.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-show
