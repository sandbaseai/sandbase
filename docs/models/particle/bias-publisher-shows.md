# Particle Bias Publisher Shows API: pricing, parameters and code examples

`particle/bias-publisher-shows` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use to list a network's shows by political lean, or only the ones in a bucket.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/bias-publisher-shows", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/bias-publisher-shows', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/bias-publisher-shows", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/bias-publisher-shows", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/bias-publisher-shows` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher.  |
| `bias` | string |  | Only these buckets, comma-separated to match any, for example LEFT,LEANS_LEFT.  |
| `sort` | string |  | lean_score on the -3 to +3 scale, evaluated_at by recency, or name.  |
| `limit` | number |  | Maximum records to return.  |
| `order` | string |  | Sort direction.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `political_context` | string |  | Restrict the corpus to one political framework before aggregating.  |
| `include_non_political` | string |  | Include shows rated NOT_POLITICAL. Set false for political shows only.  |

## Details

This API retrieves a list of podcast shows belonging to a specified publisher along with their latest political bias evaluations. It requires a publisher identifier or slug and supports filtering by bias categories, sorting by lean score or evaluation date, and pagination.

### Use cases

- Filter a network's podcast roster to locate shows assigned to specific political lean buckets.
- Order a publisher's catalog by numerical lean score to assess overall editorial balance.
- Exclude non-political shows to audit only politically oriented programming across a network.
- Review recently evaluated shows by sorting records against the evaluation date.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/bias-publisher-shows" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher. |
| `bias` | string | No | Only these buckets, comma-separated to match any, for example LEFT,LEANS_LEFT. |
| `political_context` | string | No | Restrict the corpus to one political framework before aggregating. |
| `include_non_political` | string | No | Include shows rated NOT_POLITICAL. Set false for political shows only. |
| `sort` | string | No | lean_score on the -3 to +3 scale, evaluated_at by recency, or name. |
| `order` | string | No | Sort direction. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "dfbebb5a4a92383b1ce90dc052f3d88b5dbb47dff26b8c7b776a8570b7d71eb1",
      "capability": "bias/publisher/shows",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "awa1W1fer0F",
      "feedbackToken": "v1.WyJkZmJlYmI1YTRhOTIzODNiMWNlOTBkYzA1MmYzZDg4YjVkYmI0N2RmZjI2YjhjN2I3NzZhODU3MGI3ZDcxZWIxIiwicGFydGljbGUiLCJiaWFzL3B1Ymxpc2hlci9zaG93cyIsMTc5NzE4MDk3NV0.uZ...",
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
      "providerRequestId": "6030c83d-35fe-4887-8784-fccbdbf31182"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique request identifier generated by the platform. |
| `alexandria[].capability` | The capability name corresponding to this endpoint. |
| `alexandria[].provider` | Name of the upstream data service providing the show analysis. |
| `alexandria[].providerRequestId` | Unique request identifier generated by the upstream provider. |
| `alexandria[].error.code` | Error classification string, such as not_found when a publisher does not exist. |
| `alexandria[].error.message` | Explanation of the error and guidance on resolving it. |
| `alexandria[].error.status` | HTTP status code associated with the error condition. |
| `alexandria[].feedbackRef` | Opaque reference token used when submitting feedback regarding the response. |

### Notes

- Publisher slugs (such as bbc-radio-4) or IDs can be discovered using [particle/podcasts-publishers](/apis/particle/podcasts-publishers) or [particle/bias-publisher](/apis/particle/bias-publisher).
- Pagination is handled via limit and cursor; pass the cursor string from the previous page alongside unchanged filter values to request subsequent records.
- The bias filter accepts comma-separated buckets (for example, LEFT,LEANS_LEFT), and lean_score values are rated on a continuous scale from -3 to +3.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/bias-publisher-shows.json`](../../../catalog/models/particle/bias-publisher-shows.json) · Store page: https://www.sandbase.ai/model/particle/bias-publisher-shows
