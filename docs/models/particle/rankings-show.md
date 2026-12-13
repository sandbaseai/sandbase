# Particle Rankings Show API: pricing, parameters and code examples

`particle/rankings-show` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use for where a show charts today, everywhere it charts.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/rankings-show", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/rankings-show', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/rankings-show", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/rankings-show", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/rankings-show` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `limit` | number |  | Maximum records to return. Omit for all of them.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

This endpoint returns every active chart placement for a podcast across supported platforms, countries, and categories. It requires a valid podcast identifier, such as a Particle ID, a system-generated slug, or an Apple collection ID. Optional pagination parameters allow control over the number of records returned.

### Use cases

- Check all international and category charts where a specific show currently ranks.
- Track chart visibility across different podcast platforms for a newly launched show.
- Audit a competitor show's current chart positions across various genres.
- Verify current chart appearances before committing ad spend to a specific podcast.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/rankings-show" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `limit` | number | No | Maximum records to return. Omit for all of them. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "25c087630147bcc3664a2b6f64ca6c9a1deabe5cb7b86a0a57828b78c064d365",
      "capability": "rankings/show",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aib7jVUR2EX",
      "feedbackToken": "v1.WyIyNWMwODc2MzAxNDdiY2MzNjY0YTJiNmY2NGNhNmM5YTFkZWFiZTVjYjdiODZhMGE1NzgyOGI3OGMwNjRkMzY1IiwicGFydGljbGUiLCJyYW5raW5ncy9zaG93IiwxNzk3MTgwOTY4XQ.makW-5agYOr...",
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
      "providerRequestId": "09014841-0871-4124-9d6e-bff71fa91f0d"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | A list of platform execution results and response payloads for the query. |
| `alexandria[].alexandriaId` | The unique hex-encoded identifier for the specific execution record. |
| `alexandria[].capability` | The endpoint capability executed, which is rankings/show for this request. |
| `alexandria[].error.code` | A short machine-readable error string, such as not_found when the ID does not exist. |
| `alexandria[].error.message` | A human-readable explanation of why the request failed. |
| `alexandria[].error.status` | The HTTP status code representing the outcome of the request, such as 404. |
| `alexandria[].feedbackToken` | An opaque token string used to report issues or missing data regarding the query. |
| `alexandria[].provider` | The name of the underlying data service handling the request, such as particle. |
| `alexandria[].providerRequestId` | The UUID assigned to this request by the data provider. |

### Notes

- The id field must be a valid Particle ID, an Apple collection ID, or a slug retrieved directly from search endpoints such as [particle/podcasts-search](/apis/particle/podcasts-search); manually generated slugs return a 404 error.
- When limit is omitted, the API returns all current chart appearances across all regions and categories.
- Use the opaque cursor string returned from previous pages to paginate through results, keeping all other filter arguments identical.
- For a single aggregated ranking metric instead of individual chart placements, use [particle/rankings-show-summary](/apis/particle/rankings-show-summary).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/rankings-show.json`](../../../catalog/models/particle/rankings-show.json) · Store page: https://www.sandbase.ai/model/particle/rankings-show
