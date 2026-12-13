# Particle Advertising Publisher Shows API: pricing, parameters and code examples

`particle/advertising-publisher-shows` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use for which of a network's shows carry the advertising.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-publisher-shows", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-publisher-shows', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-publisher-shows", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-publisher-shows", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-publisher-shows` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

The Particle Advertising Publisher Shows API returns a publisher's podcast shows sorted by ad volume along with their monetization metrics. It requires a publisher identifier or slug, with optional parameters for result limits and pagination cursors.

### Use cases

- Identify which shows in a publisher's network carry the most advertising placements.
- Evaluate show-level monetization volume across a specific podcast network.
- Compare ad load distribution among different shows owned by the same publisher.
- Target ad insertion opportunities on a network's most heavily commercialized shows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-publisher-shows" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "20845518eb134d8287c99155bd90212693f47cf1e974acc6099386ae76466681",
      "capability": "advertising/publisher/shows",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "a2W3UqMjoCo",
      "feedbackToken": "v1.WyIyMDg0NTUxOGViMTM0ZDgyODdjOTkxNTViZDkwMjEyNjkzZjQ3Y2YxZTk3NGFjYzYwOTkzODZhZTc2NDY2NjgxIiwicGFydGljbGUiLCJhZHZlcnRpc2luZy9wdWJsaXNoZXIvc2hvd3MiLDE3OTcxOD...",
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
      "providerRequestId": "fda3d5e7-0dc0-40bf-b8e6-a392de005b26"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing the capability execution results and metadata for the requested publisher. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier for this query execution. |
| `alexandria[].capability` | The specific capability invoked, returning 'advertising/publisher/shows'. |
| `alexandria[].provider` | The data provider processing the request, in this case 'particle'. |
| `alexandria[].providerRequestId` | UUID assigned by the provider to trace the specific API request. |
| `alexandria[].feedbackRef` | Short alphanumeric reference code used when submitting feedback about the query. |
| `alexandria[].feedbackToken` | Versioned cryptographic token required to authenticate feedback submissions. |
| `alexandria[].error.code` | Machine-readable error string, such as 'not_found' when an invalid publisher ID is queried. |
| `alexandria[].error.message` | Human-readable description explaining the error and suggesting remediation. |

### Notes

- The 'id' parameter accepts a publisher slug (such as 'iheartpodcasts') or an internal ID; valid values can be discovered using [particle/podcasts-publishers](/apis/particle/podcasts-publishers).
- Pagination uses an opaque 'cursor' string returned from prior requests alongside the 'limit' parameter.
- To retrieve a publisher's show catalog sorted by audience reach and popularity instead of monetization metrics, use [particle/podcasts-publisher-shows](/apis/particle/podcasts-publisher-shows).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-publisher-shows.json`](../../../catalog/models/particle/advertising-publisher-shows.json) · Store page: https://www.sandbase.ai/model/particle/advertising-publisher-shows
