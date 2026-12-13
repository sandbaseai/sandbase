# Particle Suitability Publisher Shows API: pricing, parameters and code examples

`particle/suitability-publisher-shows` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use to build an inclusion or exclusion list inside one network: its shows by tier, or the ones exposed in a category.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/suitability-publisher-shows", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/suitability-publisher-shows', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/suitability-publisher-shows", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/suitability-publisher-shows", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/suitability-publisher-shows` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher.  |
| `sort` | string |  | risk_desc puts the riskiest first, risk_asc the safest, recently_evaluated the newest assessment.  |
| `tier` | string |  | Only these tiers, comma-separated to match any, for example UNSAFE,SENSITIVE.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `category` | string |  | Only shows exposed in this category.  |
| `treatment` | string |  | With category: only count exposure whose treatment equals this value.  |
| `min_prevalence` | string |  | With category: only count exposure at or above this prevalence. INCIDENTAL is any non-NONE prevalence.  |

## Details

The Particle Suitability Publisher Shows API returns brand suitability assessments for podcasts produced by a specified publisher. It provides each show's safety tier, confidence score, and flagged content categories. Requests require a publisher ID or slug, with optional filters for safety tiers, specific categories, content prevalence, and sorting preferences.

### Use cases

- Compile an advertising inclusion list containing only shows graded as safe within a podcast publisher's roster.
- Filter a publisher's podcast catalog to identify shows flagged for adult or sensitive content categories.
- Sort a publisher's inventory by content risk level to evaluate brand safety exposure across ad buys.
- Audit newly evaluated shows across a network to monitor recent shifts in content suitability ratings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/suitability-publisher-shows" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher. |
| `tier` | string | No | Only these tiers, comma-separated to match any, for example UNSAFE,SENSITIVE. |
| `category` | string | No | Only shows exposed in this category. |
| `min_prevalence` | string | No | With category: only count exposure at or above this prevalence. INCIDENTAL is any non-NONE prevalence. |
| `treatment` | string | No | With category: only count exposure whose treatment equals this value. |
| `sort` | string | No | risk_desc puts the riskiest first, risk_asc the safest, recently_evaluated the newest assessment. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "d6ea24b43c57a43c65a5f3ab17ffaef4c7c1a9c31d6ff3d117ce7962e0153b97",
      "capability": "suitability/publisher/shows",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aHeobbVtY_x",
      "feedbackToken": "v1.WyJkNmVhMjRiNDNjNTdhNDNjNjVhNWYzYWIxN2ZmYWVmNGM3YzFhOWMzMWQ2ZmYzZDExN2NlNzk2MmUwMTUzYjk3IiwicGFydGljbGUiLCJzdWl0YWJpbGl0eS9wdWJsaXNoZXIvc2hvd3MiLDE3OTcxOD...",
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
      "providerRequestId": "9648936f-e224-4b1d-9ab0-41c774447577"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | A list containing the response payloads and status records for each processed request. |
| `alexandria[].alexandriaId` | A unique hex-encoded identifier for the execution of the request. |
| `alexandria[].capability` | The specific capability name executed by the provider, such as suitability/publisher/shows. |
| `alexandria[].error.code` | A short machine-readable error string indicating why the request failed, such as not_found. |
| `alexandria[].error.message` | A plain-text description of the error and instructions for resolving it. |
| `alexandria[].error.status` | The standard HTTP status code associated with the error result, such as 404. |
| `alexandria[].feedbackRef` | An internal reference code for tracing the request. |
| `alexandria[].feedbackToken` | A base64-encoded token passed along to provide feedback or file issue reports. |
| `alexandria[].provider` | The provider system handling the suitability assessment data, returned as particle. |
| `alexandria[].providerRequestId` | The UUID assigned to track the specific operation by the backend provider. |

### Notes

- Publisher identifiers must be valid slugs (such as 'bbc-radio-4') or IDs; you can discover publisher records using [particle/podcasts-publishers](/apis/particle/podcasts-publishers).
- Pagination is handled via the 'cursor' parameter; repeat the exact same request filters when fetching subsequent pages.
- Results can be sorted by 'risk_desc', 'risk_asc', or 'recently_evaluated', and category filters can be refined using 'min_prevalence' and 'treatment'.
- For detailed per-category reasoning and deep episode-level breakdowns of a single show, use [particle/suitability-show](/apis/particle/suitability-show).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/suitability-publisher-shows.json`](../../../catalog/models/particle/suitability-publisher-shows.json) · Store page: https://www.sandbase.ai/model/particle/suitability-publisher-shows
