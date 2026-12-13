# Particle Advertising Show Sponsors API: pricing, parameters and code examples

`particle/advertising-show-sponsors` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use for every advertiser on one show with counts and recency, or one company's brands on it.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-show-sponsors", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-show-sponsors', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-show-sponsors", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-show-sponsors", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-show-sponsors` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `limit` | number |  | Maximum records to return.  |
| `since` | string |  | Only episodes published on or after this ISO 8601 date or date-time.  |
| `until` | string |  | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `company_id` | string |  | Only sponsors linked to this company: a multi-brand advertiser's footprint on one show.  |

## Details

This API returns sponsor activity on a specific podcast show, sorted with the highest volume advertisers first and network cross-promotions excluded. It requires a show identifier such as a Particle ID, verified slug, or Apple collection ID. Optional parameters filter results by parent company, date ranges, and page size.

### Use cases

- List all commercial sponsors on a podcast show along with ad frequency and placement recency.
- Inspect the footprint of a multi-brand corporation on a specific show using its company ID.
- Analyze a podcast's advertising partners across a specific time window using ISO 8601 date ranges.
- Prospect potential podcast advertisers by auditing sponsor trends on competing shows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-show-sponsors" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `company_id` | string | No | Only sponsors linked to this company: a multi-brand advertiser's footprint on one show. |
| `since` | string | No | Only episodes published on or after this ISO 8601 date or date-time. |
| `until` | string | No | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "19cd4b45b79fbfe8160bf3603155834d790a84c5a41b8f046deedaec3965b885",
      "capability": "advertising/show/sponsors",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "a1gUn2ZhP2F",
      "feedbackToken": "v1.WyIxOWNkNGI0NWI3OWZiZmU4MTYwYmYzNjAzMTU1ODM0ZDc5MGE4NGM1YTQxYjhmMDQ2ZGVlZGFlYzM5NjViODg1IiwicGFydGljbGUiLCJhZHZlcnRpc2luZy9zaG93L3Nwb25zb3JzIiwxNzk3MTgwOT...",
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
      "providerRequestId": "8a0140a4-179c-4aa2-9708-9195a3bbd314"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique hex-encoded execution identifier for the request record. |
| `alexandria[].capability` | The capability executed by the request, represented as advertising/show/sponsors. |
| `alexandria[].error.code` | Machine-readable error string, such as not_found when an ID does not exist. |
| `alexandria[].error.message` | Text description explaining the error condition and resolution steps. |
| `alexandria[].error.status` | Standard HTTP status code representing the outcome of the capability call. |
| `alexandria[].feedbackRef` | Short alphanumeric tracking token used to reference this specific execution. |
| `alexandria[].provider` | Identifier of the data provider that processed the show sponsor query. |
| `alexandria[].providerRequestId` | Provider-assigned UUID tracking the underlying service request. |

### Notes

- The `id` parameter accepts a Particle ID, an Apple collection ID, or an exact slug returned by search endpoints like [particle/podcasts-search](/apis/particle/podcasts-search); manually generated slugs return a 404 error.
- Date boundaries `since` and `until` require ISO 8601 formatted dates or timestamps to restrict which published episodes are evaluated.
- Pagination is handled using the opaque `cursor` string, which must be passed alongside identical request filters to retrieve subsequent pages.
- Cross-reference sponsor records against [particle/advertising-sponsor](/apis/particle/advertising-sponsor) for individual sponsor profiles and ad placement histories.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-show-sponsors.json`](../../../catalog/models/particle/advertising-show-sponsors.json) · Store page: https://www.sandbase.ai/model/particle/advertising-show-sponsors
