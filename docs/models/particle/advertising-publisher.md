# Particle Advertising Publisher API: pricing, parameters and code examples

`particle/advertising-publisher` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use for how a network is monetised and who buys across it.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-publisher", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-publisher', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-publisher", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-publisher", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-publisher` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher.  |

## Details

This API returns aggregate advertising metrics across a podcast publisher's entire catalogue, including total ad counts, catalogue coverage, read-type splits, and top network sponsors. It requires an `id` parameter specifying the publisher's slug or unique identifier.

### Use cases

- Evaluate how heavily a podcast network monetizes its inventory across host-read and programmatic slots.
- Identify top brands and multi-show buyers purchasing ad inventory across a network.
- Benchmark publisher-level ad load and coverage when planning media buying campaigns.
- Assess sponsor concentration across competing podcast networks.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-publisher" \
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
      "alexandriaId": "5a84b88a598dfa56ea4c1815d0c9a677f48eb35603e447102939141aad11df88",
      "capability": "advertising/publisher",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aUBBfQh4vKT",
      "feedbackToken": "v1.WyI1YTg0Yjg4YTU5OGRmYTU2ZWE0YzE4MTVkMGM5YTY3N2Y0OGViMzU2MDNlNDQ3MTAyOTM5MTQxYWFkMTFkZjg4IiwicGFydGljbGUiLCJhZHZlcnRpc2luZy9wdWJsaXNoZXIiLDE3OTcxODA5NDhd.B...",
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
      "providerRequestId": "27cb0532-a273-4f1a-bcc2-f1156ee67d61"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique internal identifier for the execution record. |
| `alexandria[].capability` | The capability executed by the provider, matching the requested endpoint function. |
| `alexandria[].provider` | The data provider that handled the request. |
| `alexandria[].providerRequestId` | Unique transaction identifier assigned by the provider. |
| `alexandria[].error.code` | Machine-readable error string, such as 'not_found' when a slug or identifier does not exist. |
| `alexandria[].error.message` | Human-readable explanation of why the query failed. |
| `alexandria[].error.status` | HTTP status code corresponding to the error condition. |
| `alexandria[].feedbackRef` | Alphanumeric reference string used to log or track issues with this response. |

### Notes

- The `id` parameter accepts publisher slugs (such as `iheartpodcasts` or `bbc-radio-4`) or publisher IDs retrieved from show or search responses.
- Invalid or missing identifiers return a 404 status code with an `error.code` of `not_found`.
- To analyze a network's individual shows ranked by advertising volume rather than aggregate figures, use [particle/advertising-publisher-shows](/apis/particle/advertising-publisher-shows).
- To locate publisher slugs or identifiers, query [particle/podcasts-publishers](/apis/particle/podcasts-publishers).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-publisher.json`](../../../catalog/models/particle/advertising-publisher.json) · Store page: https://www.sandbase.ai/model/particle/advertising-publisher
