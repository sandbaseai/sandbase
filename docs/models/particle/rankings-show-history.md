# Particle Rankings Show History API: pricing, parameters and code examples

`particle/rankings-show-history` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use for a show's chart trajectory over time.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/rankings-show-history", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/rankings-show-history', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/rankings-show-history", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/rankings-show-history", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/rankings-show-history` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `limit` | number |  | Maximum records to return.  |
| `since` | string |  | Lower bound on captured_at, ISO 8601.  |
| `until` | string |  | Upper bound on captured_at, ISO 8601.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `source` | string |  | Ranking source platform.  |
| `country` | string |  | ISO 3166-1 alpha-2 country code, for example us, gb, jp. Case-insensitive.  |
| `chart_type` | string |  | Chart variant within the source. Only top_podcasts exists today.  |
| `category_slug` | string |  | Category slug, for example comedy or business. Omit for the overall chart.  |

## Details

This API retrieves historical chart ranking entries for a specified podcast show across various platforms and chart categories. It requires a valid show identifier such as a slug, Particle ID, or numeric Apple collection ID, and accepts optional filters for platform source, country, category, and date boundaries.

### Use cases

- Track historical podcast chart movements before and after key marketing campaigns or guest releases.
- Compare ranking trends for a single show across different international markets over time.
- Analyze how a show's performance within a specific category compares to its rank on overall charts.
- Audit long-term chart rank durability when evaluating podcast sponsorship or acquisition targets.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/rankings-show-history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `source` | string | No | Ranking source platform. |
| `chart_type` | string | No | Chart variant within the source. Only top_podcasts exists today. |
| `country` | string | No | ISO 3166-1 alpha-2 country code, for example us, gb, jp. Case-insensitive. |
| `category_slug` | string | No | Category slug, for example comedy or business. Omit for the overall chart. |
| `since` | string | No | Lower bound on captured_at, ISO 8601. |
| `until` | string | No | Upper bound on captured_at, ISO 8601. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "ba48aabe3827652db6db215edff2cde00df37bf5ae36b3ca3910d5600568d0e3",
      "capability": "rankings/show/history",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aEM_XOx5YSG",
      "feedbackToken": "v1.WyJiYTQ4YWFiZTM4Mjc2NTJkYjZkYjIxNWVkZmYyY2RlMDBkZjM3YmY1YWUzNmIzY2EzOTEwZDU2MDA1NjhkMGUzIiwicGFydGljbGUiLCJyYW5raW5ncy9zaG93L2hpc3RvcnkiLDE3OTcxODA5Njld.3...",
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
      "providerRequestId": "c62ae617-b43d-4337-810b-9a5b9f531d7d"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing provider execution details and response metadata. |
| `alexandria[].alexandriaId` | Unique hex-encoded execution identifier for the request record. |
| `alexandria[].capability` | The capability or endpoint invoked, represented as a string (such as rankings/show/history). |
| `alexandria[].error.code` | Machine-readable error string indicating why the request could not be fulfilled. |
| `alexandria[].error.message` | Human-readable explanation of the error. |
| `alexandria[].error.status` | HTTP status code integer associated with the response error. |
| `alexandria[].feedbackRef` | Reference identifier string used when submitting feedback about the query. |
| `alexandria[].provider` | Name of the upstream service provider servicing the request. |
| `alexandria[].providerRequestId` | Unique request UUID assigned by the underlying provider. |

### Notes

- Podcast identifiers must be taken directly from search endpoints like [particle/podcasts-search](/apis/particle/podcasts-search); constructed slugs will return a 404 error.
- Country filtering expects a case-insensitive two-letter ISO 3166-1 alpha-2 code, and date bounds for 'since' and 'until' must be formatted as ISO 8601 strings.
- Pagination is controlled using the 'limit' parameter and an opaque 'cursor' string; repeat the identical query filters on subsequent page requests.
- To view current chart standings rather than full time series history, query [particle/rankings-show](/apis/particle/rankings-show).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/rankings-show-history.json`](../../../catalog/models/particle/rankings-show-history.json) · Store page: https://www.sandbase.ai/model/particle/rankings-show-history
