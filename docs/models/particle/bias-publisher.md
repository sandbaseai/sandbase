# Particle Bias Publisher API: pricing, parameters and code examples

`particle/bias-publisher` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use for a network's political profile as a whole: how political its catalogue is and which way it leans.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/bias-publisher", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/bias-publisher', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/bias-publisher", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/bias-publisher", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/bias-publisher` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher.  |

## Details

The Particle Bias Publisher API returns political bias metrics aggregated across an entire podcast publisher's catalogue, including coverage rates, political share, average lean on a -3 to +3 scale, lean diversity, and distribution across political buckets and regions. It requires a publisher slug or unique identifier as input. If the provided identifier does not exist, the API returns a structured not-found error with recovery instructions.

### Use cases

- Assess the overall political alignment and catalog balance of a podcast network before placing brand sponsorships.
- Compare average political lean scores across multiple media networks for market research.
- Determine what share of a publisher's podcast library covers political subject matter.
- Evaluate political viewpoint diversity across a network's distributed programming.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/bias-publisher" \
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
      "alexandriaId": "6522c0b77fc61daeed3856a111b54d6df1a9f071219b0dd1616dd72da9c2b00c",
      "capability": "bias/publisher",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "a7NsVygQN34",
      "feedbackToken": "v1.WyI2NTIyYzBiNzdmYzYxZGFlZWQzODU2YTExMWI1NGQ2ZGYxYTlmMDcxMjE5YjBkZDE2MTZkZDcyZGE5YzJiMDBjIiwicGFydGljbGUiLCJiaWFzL3B1Ymxpc2hlciIsMTc5NzE4MDk3M10.GY0NUS9YF_...",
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
      "providerRequestId": "429521aa-cda5-4b9f-b980-25969391fc47"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | The list of response payloads and operational status objects corresponding to the request. |
| `alexandria[].alexandriaId` | The unique hex-encoded identifier assigned to this query execution. |
| `alexandria[].capability` | The specific capability name invoked for this endpoint, such as 'bias/publisher'. |
| `alexandria[].error.code` | A machine-readable string indicating the failure reason, such as 'not_found'. |
| `alexandria[].error.message` | A human-readable explanation of the error and guidance on where to source valid identifiers. |
| `alexandria[].error.status` | The HTTP-style numeric status code representing the outcome, such as 404. |
| `alexandria[].provider` | The name of the underlying data service provider handling the query. |
| `alexandria[].providerRequestId` | The UUID tracking this specific request within the provider's execution infrastructure. |

### Notes

- The required `id` parameter accepts publisher slugs (such as `iheartpodcasts` or `bbc-radio-4`) or publisher ID strings.
- Valid publisher IDs and slugs can be discovered using [particle/podcasts-publishers](/apis/particle/podcasts-publishers) or [particle/podcasts-search](/apis/particle/podcasts-search).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/bias-publisher.json`](../../../catalog/models/particle/bias-publisher.json) · Store page: https://www.sandbase.ai/model/particle/bias-publisher
