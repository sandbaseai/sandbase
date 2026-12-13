# Particle Bias Show API: pricing, parameters and code examples

`particle/bias-show` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use for where a show sits politically and why, with the evidence to quote.

## Pricing

- **$0.05 per call** (USD)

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

Returns a podcast's full political bias evaluation, including its classification bucket, confidence level, reasoning framework, and supporting transcript evidence. It requires a valid podcast identifier such as a platform slug, Particle ID, or Apple collection ID. If a show has not yet been analyzed, the API returns a not found error.

### Use cases

- Assess a podcast's political leanings and confidence metrics prior to ad placement or sponsorship.
- Retrieve source transcript citations and web evidence that explain why a show received a specific bias rating.
- Monitor editorial balance and viewpoint diversity across a network of podcast titles.
- Verify underlying evidence by reviewing the sample episodes evaluated during the bias analysis.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "f9cf0d5537ed890c3881ad34fc662b8d1d54d624b0f9e048d646e4ace449f233",
      "capability": "bias/show",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aNzHvF6eXmY",
      "feedbackToken": "v1.WyJmOWNmMGQ1NTM3ZWQ4OTBjMzg4MWFkMzRmYzY2MmI4ZDFkNTRkNjI0YjBmOWUwNDhkNjQ2ZTRhY2U0NDlmMjMzIiwicGFydGljbGUiLCJiaWFzL3Nob3ciLDE3OTcxODA5NzJd.hT2TpFX-9Sq4vT0BX...",
      "nextStep": {
        "ifNotFound": {
          "call": {
            "capability": "report-missing-data",
            "options": {
              "need": "<exactly what data you needed>",
              "tried": [
                {
                  "input": "<exactly what you asked it>",
                  "outcome": "<what came back, or how it failed>",
                  "used": "<what you used>"
                }
              ]
            },
            "provider": "firecrawl"
          },
          "note": "If you have already tried everything you could to find this data and still could not find it, you can report it with firecrawl/report-missing-data. It is free."
        }
      },
      "provider": "particle",
      "providerRequestId": "6df0e08b-f4a0-45f7-9cd8-b6e6dd1e52d5"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique tracking identifier for the API execution record. |
| `alexandria[].capability` | The specific capability called, formatted as a string such as bias/show. |
| `alexandria[].error.code` | Machine-readable error classification string, such as not_found. |
| `alexandria[].error.message` | Plain-text description detailing the error and guidance on correcting the input. |
| `alexandria[].error.status` | HTTP status code integer associated with the error response, such as 404. |
| `alexandria[].provider` | The service provider executing the bias analysis query. |
| `alexandria[].providerRequestId` | Unique request identifier generated by the upstream provider. |

### Notes

- The id parameter accepts a Particle ID, a numeric Apple collection ID, or an official slug obtained from endpoints like [particle/podcasts-search](/apis/particle/podcasts-search); hand-crafted slugs will return a 404 error.
- Shows that have not yet undergone political bias analysis will return a 404 not_found error.
- For general show metadata containing only the top-level bias bucket, query [particle/podcasts-show](/apis/particle/podcasts-show).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/bias-show.json`](../../../catalog/models/particle/bias-show.json) · Store page: https://www.sandbase.ai/model/particle/bias-show
