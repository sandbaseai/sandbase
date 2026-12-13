# Particle Advertising Show Prospects API: pricing, parameters and code examples

`particle/advertising-show-prospects` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use as a prospecting list for a show selling its own inventory: who buys shows like mine and has not bought me.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-show-prospects", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-show-prospects', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-show-prospects", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-show-prospects", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-show-prospects` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `include` | string |  | Optional sections, comma-separated: via for the related shows that run each sponsor; contacts for up to three people at the sponsor's company likely to own the decision.  |
| `min_score` | number |  | Only recommendations at or above this score; band is the recommended filter.  |
| `active_since` | string |  | Only sponsors whose most recent ad across the related shows is on or after this date.  |
| `exclude_top_advertisers` | number |  | Drop the N most active advertisers corpus-wide, which every list already names.  |

## Details

This endpoint returns a ranked list of prospective advertisers that have sponsored related podcasts but have not yet purchased ads on the specified show. It requires a valid podcast slug, Particle ID, or Apple collection ID, with optional filters for minimum score, recency, and top advertiser exclusions. Results are empty if the related show network for the target podcast has not yet been computed.

### Use cases

- Building an outbound sales prospect list of niche sponsors currently buying inventory on peer podcasts.
- Excluding high-volume, corpus-wide buyers to discover smaller advertisers tailored to a show's specific category.
- Retrieving decision-maker contact details for sponsor companies actively advertising on competing shows.
- Filtering for recent advertising activity by setting an active date cutoff across related podcast inventory.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-show-prospects" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `include` | string | No | Optional sections, comma-separated: via for the related shows that run each sponsor; contacts for up to three people at the sponsor's company likely to own the decision. |
| `min_score` | number | No | Only recommendations at or above this score; band is the recommended filter. |
| `active_since` | string | No | Only sponsors whose most recent ad across the related shows is on or after this date. |
| `exclude_top_advertisers` | number | No | Drop the N most active advertisers corpus-wide, which every list already names. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "f326b5cbc899698e0e221dd7358bb1e17461199a0d879cdc5ca72b7986ed8514",
      "capability": "advertising/show/prospects",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "ayU7pQ0uUvi",
      "feedbackToken": "v1.WyJmMzI2YjVjYmM4OTk2OThlMGUyMjFkZDczNThiYjFlMTc0NjExOTlhMGQ4NzljZGM1Y2E3MmI3OTg2ZWQ4NTE0IiwicGFydGljbGUiLCJhZHZlcnRpc2luZy9zaG93L3Byb3NwZWN0cyIsMTc5NzE4MD...",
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
      "providerRequestId": "55bd6595-e45b-4098-8988-563080a57c4b"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | Array containing provider execution results, status details, and payload envelopes. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier for the execution record. |
| `alexandria[].capability` | The capability name executed, represented as a string path. |
| `alexandria[].error.code` | Machine-readable error category string, such as not_found. |
| `alexandria[].error.message` | Descriptive explanation of the error and guidance on correcting the request. |
| `alexandria[].error.status` | Integer HTTP-equivalent status code for the capability result. |
| `alexandria[].provider` | The data provider responsible for processing the request. |
| `alexandria[].providerRequestId` | UUID tracking string assigned by the provider to identify this specific query execution. |

### Notes

- The `id` parameter must be an authentic identifier or slug obtained from endpoints like [particle/podcasts-search](/apis/particle/podcasts-search); manually generated slugs return a 404 error.
- Pagination uses an opaque `cursor` string; pass the exact same query parameters alongside the cursor to retrieve subsequent pages.
- The `include` parameter accepts comma-separated values `via` (to list the related shows running each sponsor) and `contacts` (to return up to three decision-maker contacts per sponsor company).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-show-prospects.json`](../../../catalog/models/particle/advertising-show-prospects.json) · Store page: https://www.sandbase.ai/model/particle/advertising-show-prospects
