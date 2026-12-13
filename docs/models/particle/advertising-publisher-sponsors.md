# Particle Advertising Publisher Sponsors API: pricing, parameters and code examples

`particle/advertising-publisher-sponsors` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use for who buys a network, and which of them buy it as a bundle: sort by podcast_coverage with a minimum.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-publisher-sponsors", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-publisher-sponsors', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-publisher-sponsors", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-publisher-sponsors", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-publisher-sponsors` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Sponsor name, case-insensitive partial match.  |
| `id` | string | yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher.  |
| `sort` | string |  | ad_count for volume, podcast_coverage for network buyers, episode_reach for breadth.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `min_podcast_coverage` | number |  | Only sponsors on at least this many of the publisher's shows.  |

## Details

This API retrieves active sponsors across a podcast publisher's catalogue, along with metrics measuring each sponsor's catalogue coverage. It requires a publisher slug or identifier, and supports optional filtering by sponsor name, minimum podcast coverage, sort order, and cursor-based pagination.

### Use cases

- Identify sponsors that buy advertising bundles across an entire podcast network.
- Rank network sponsors by total ad volume or reach across show episodes.
- Filter for sponsors that advertise on a minimum number of shows within a publisher's catalogue.
- Search for a specific brand to check if it advertises across a given publisher's network.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-publisher-sponsors" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher. |
| `q` | string | No | Sponsor name, case-insensitive partial match. |
| `sort` | string | No | ad_count for volume, podcast_coverage for network buyers, episode_reach for breadth. |
| `min_podcast_coverage` | number | No | Only sponsors on at least this many of the publisher's shows. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "825cc8d724f6792390e16b9fb0dcf0ff5251dac18430586577e25b4d8c3c80ee",
      "capability": "advertising/publisher/sponsors",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aVeZc5h_CUk",
      "feedbackToken": "v1.WyI4MjVjYzhkNzI0ZjY3OTIzOTBlMTZiOWZiMGRjZjBmZjUyNTFkYWMxODQzMDU4NjU3N2UyNWI0ZDhjM2M4MGVlIiwicGFydGljbGUiLCJhZHZlcnRpc2luZy9wdWJsaXNoZXIvc3BvbnNvcnMiLDE3OT...",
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
      "providerRequestId": "6034c38b-a379-45c7-b128-43f4e96d6357"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing the provider response, metadata, and error details for the execution. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier string for the request execution. |
| `alexandria[].capability` | The capability called by the platform, such as advertising/publisher/sponsors. |
| `alexandria[].error.code` | Short machine-readable error string, such as not_found. |
| `alexandria[].error.message` | Plain-text explanation of why the query failed. |
| `alexandria[].error.status` | HTTP status code integer for the error, such as 404. |
| `alexandria[].provider` | Identifier string of the downstream service provider. |
| `alexandria[].providerRequestId` | UUID string identifying the specific request on the downstream provider. |

### Notes

- Valid publisher IDs and slugs can be discovered using [particle/podcasts-publishers](/apis/particle/podcasts-publishers) or [particle/podcasts-search](/apis/particle/podcasts-search).
- Results can be sorted by ad_count for overall volume, podcast_coverage for network-wide buyers, or episode_reach for listener breadth.
- Pagination is handled via an opaque cursor token; omit cursor on the initial call and supply it alongside identical query filters on subsequent calls.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-publisher-sponsors.json`](../../../catalog/models/particle/advertising-publisher-sponsors.json) · Store page: https://www.sandbase.ai/model/particle/advertising-publisher-sponsors
