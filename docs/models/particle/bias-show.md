# Particle Bias Show API: pricing, parameters and code examples

`particle/bias-show` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for where a show sits politically and why, with the evidence to quote.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/bias-show", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/bias-show', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/bias-show", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/bias-show", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/bias-show` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |

## Details

The show's most recent political bias analysis, returned directly: the result bucket, confidence, the political framework, the reasoning, the transcript and web evidence, and the sample episodes. 404 when not yet analysed.

### When to use

Use for where a show sits politically and why, with the evidence to quote. The bucket alone rides on every show record as bias.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/bias-show" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": "<result>",
  "confidence": "<confidence>",
  "political_context": "<political_context>",
  "political_context_detail": "<political_context_detail>",
  "reasoning": "<reasoning>",
  "transcript_evidence": "<transcript_evidence>",
  "web_research_evidence": "<web_research_evidence>",
  "sample_episode_ids": [],
  "episodes_analyzed": 0,
  "evaluated_at": "<evaluated_at>"
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/bias-show.json`](../../../catalog/models/particle/bias-show.json) · Store page: https://www.sandbase.ai/model/particle/bias-show
