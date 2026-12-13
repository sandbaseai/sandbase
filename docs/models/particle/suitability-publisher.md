# Particle Suitability Publisher API: pricing, parameters and code examples

`particle/suitability-publisher` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use for how brand-safe a network's catalogue is as a whole and where its exposure sits.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/suitability-publisher", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/suitability-publisher', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/suitability-publisher", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/suitability-publisher", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/suitability-publisher` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher.  |

## Details

This API returns rolled-up brand suitability metrics across all analyzed shows under a podcast publisher, including risk tier distributions, category exposure, primary concerns, and coverage statistics. It requires a valid publisher slug or publisher ID passed in the request body.

### Use cases

- Evaluating an entire podcast network's catalog against brand safety guidelines before executing ad buys.
- Comparing risk tier distributions and confidence scores across different podcast publishers.
- Assessing how comprehensively a publisher's catalog has been analyzed using the returned coverage indicators.
- Identifying specific sensitive categories that drive content risk across a publisher's programming.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/suitability-publisher" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "d0cdefac27525864147ec2d7cd5361e65675244d92349d7da9085d7a38bb7e7b",
      "capability": "suitability/publisher",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "avGaqqWARcD",
      "feedbackToken": "v1.WyJkMGNkZWZhYzI3NTI1ODY0MTQ3ZWMyZDdjZDUzNjFlNjU2NzUyNDRkOTIzNDlkN2RhOTA4NWQ3YTM4YmI3ZTdiIiwicGFydGljbGUiLCJzdWl0YWJpbGl0eS9wdWJsaXNoZXIiLDE3OTcxODA5OTBd.6...",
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
      "providerRequestId": "dbe7e33e-847b-46f9-a0ae-a708742393d6"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing response data or execution metadata for the requested publisher suitability query. |
| `alexandria[].alexandriaId` | Unique hex-encoded identifier for the execution record. |
| `alexandria[].capability` | The capability invoked, set to 'suitability/publisher'. |
| `alexandria[].provider` | The service provider executing the capability. |
| `alexandria[].providerRequestId` | UUID assigned by the provider to track the specific request. |
| `alexandria[].error` | Container object detailing failure information if the publisher was not located. |
| `alexandria[].error.code` | Standard error code string, such as 'not_found'. |
| `alexandria[].error.message` | Human-readable description explaining the error and suggested resolution. |
| `alexandria[].error.status` | Numeric HTTP status code representing the outcome, such as 404. |

### Notes

- Accepts a publisher slug (such as 'iheartpodcasts' or 'bbc-radio-4') or a publisher ID in the request's 'id' parameter.
- If an invalid or unindexed slug is submitted, the API returns a 404 error object inside the response array rather than suitability metrics.
- Valid publisher identifiers and slugs can be retrieved via [particle/podcasts-publishers](/apis/particle/podcasts-publishers) or [particle/podcasts-search](/apis/particle/podcasts-search).
- To view individual show-level brand safety scores within a network, use [particle/suitability-publisher-shows](/apis/particle/suitability-publisher-shows).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/suitability-publisher.json`](../../../catalog/models/particle/suitability-publisher.json) · Store page: https://www.sandbase.ai/model/particle/suitability-publisher
