# Particle Podcasts Show Ratings API: pricing, parameters and code examples

`particle/podcasts-show-ratings` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Use to read what listeners wrote about a show.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-show-ratings", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-show-ratings', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-show-ratings", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-show-ratings", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-show-ratings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `limit` | number |  | Maximum records to return.  |
| `since` | string |  | Lower bound on posted_at, ISO 8601.  |
| `until` | string |  | Upper bound on posted_at, ISO 8601.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `locale` | string |  | Only one platform locale, for example the Apple storefront us.  |
| `min_stars` | number |  | Lower bound on the star rating.  |
| `platform_slug` | string |  | Only ratings from one platform, for example apple.  |

## Details

The Particle Podcasts Show Ratings API returns individual listener reviews and star ratings for a podcast show, ordered newest first. It requires a show identifier such as a Particle ID, a validated show slug, or an Apple collection ID. Optional parameters allow filtering by platform, locale storefront, star ratings, and publication date ranges.

### Use cases

- Read verbatim listener reviews to analyze qualitative feedback on podcast episodes or hosts.
- Monitor new negative listener ratings by filtering for ratings under a specific star threshold.
- Track listener review sentiment over time across specific regional storefronts like the United States.
- Export recent written reviews for competitive analysis against peer podcast shows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-show-ratings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `platform_slug` | string | No | Only ratings from one platform, for example apple. |
| `locale` | string | No | Only one platform locale, for example the Apple storefront us. |
| `min_stars` | number | No | Lower bound on the star rating. |
| `since` | string | No | Lower bound on posted_at, ISO 8601. |
| `until` | string | No | Upper bound on posted_at, ISO 8601. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "8e6118e43665f65af0d9c34e661a0c0ea6a4bef021908369a1f6ccdc5b7859f3",
      "capability": "podcasts/show/ratings",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aIe2e54ArcS",
      "feedbackToken": "v1.WyI4ZTYxMThlNDM2NjVmNjVhZjBkOWMzNGU2NjFhMGMwZWE2YTRiZWYwMjE5MDgzNjlhMWY2Y2NkYzViNzg1OWYzIiwicGFydGljbGUiLCJwb2RjYXN0cy9zaG93L3JhdGluZ3MiLDE3OTcxODA5MDZd.1...",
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
      "providerRequestId": "1e50c029-d7d5-4bb6-809b-7952b52c92d7"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | An array containing execution metadata and response payloads from the Particle provider. |
| `alexandria[].alexandriaId` | A unique 64-character hexadecimal identifier for the specific API query invocation. |
| `alexandria[].capability` | The internal capability name executed, such as podcasts/show/ratings. |
| `alexandria[].error.code` | A machine-readable error string indicating failure reasons, such as not_found. |
| `alexandria[].error.message` | A human-readable explanation of why the request failed. |
| `alexandria[].error.status` | The HTTP status code corresponding to the error, such as 404. |
| `alexandria[].feedbackRef` | A reference string used to correlate errors and support queries. |
| `alexandria[].provider` | The identifier of the data source provider fulfilling the request, such as particle. |
| `alexandria[].providerRequestId` | A UUID identifying the downstream request within the provider's infrastructure. |

### Notes

- Constructed show slugs will return a 404 error; obtain valid slugs or IDs directly from [particle/podcasts-search](/apis/particle/podcasts-search).
- Pagination is handled via an opaque `cursor` string; when requesting subsequent pages, preserve the original filter parameters.
- Date filters `since` and `until` must be formatted as ISO 8601 timestamps.
- For aggregated metrics and star distributions instead of individual reviews, use [particle/podcasts-show-ratings-summary](/apis/particle/podcasts-show-ratings-summary).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-show-ratings.json`](../../../catalog/models/particle/podcasts-show-ratings.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-show-ratings
