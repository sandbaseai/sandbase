# Particle Advertising Publisher Sponsors API: pricing, parameters and code examples

`particle/advertising-publisher-sponsors` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for who buys a network, and which of them buy it as a bundle: sort by podcast_coverage with a minimum.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-publisher-sponsors", "id": "bvj125PtZl0wGlioOSGOS"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-publisher-sponsors', {'id': 'bvj125PtZl0wGlioOSGOS'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-publisher-sponsors", {
  "id": "bvj125PtZl0wGlioOSGOS"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-publisher-sponsors", sandbase.Params{
	"id": "bvj125PtZl0wGlioOSGOS",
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

Returns active sponsors across a podcast publisher's catalogue alongside their catalogue coverage and placement volume. Requests require a publisher ID or slug, with optional parameters to filter by sponsor name, sort by reach or ad count, and paginate results.

### Use cases

- Identify brand sponsors that buy advertising across an entire podcast network.
- Filter for high-volume network buyers by setting a minimum podcast coverage threshold.
- Track the date range an advertiser was active across a publisher's podcast catalogue.
- Analyze the ratio of show coverage and episode reach for specific sponsors within a publisher.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-publisher-sponsors" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "bvj125PtZl0wGlioOSGOS"}'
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
  "cursor": "r.4gfFCT",
  "data": [
    {
      "ad_count": 21403,
      "company": {
        "domain": "chatgpt.com",
        "id": "chatgpt.com",
        "name": "Trucking Jobs"
      },
      "coverage_share": 0.5682730923694779,
      "episode_reach": 12513,
      "first_seen_at": "2026-07-24T20:54:54.246905Z",
      "id": "6b3NZoOs4u5CCDdPaK838Z",
      "last_seen_at": "2026-12-14T12:55:34.586321Z",
      "name": "ChatGPT",
      "podcast_coverage": 283
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | Opaque pagination cursor string to fetch the subsequent page of results. |
| `has_more` | Boolean indicating whether additional records exist beyond the current page. |
| `data[].name` | Name of the advertising sponsor. |
| `data[].company.name` | Legal or operating name of the company behind the sponsor brand. |
| `data[].company.domain` | Primary web domain associated with the sponsoring company. |
| `data[].ad_count` | Total count of ad spots detected for the sponsor across the publisher's catalogue. |
| `data[].podcast_coverage` | Total count of distinct podcast shows belonging to this publisher that featured the sponsor. |
| `data[].coverage_share` | Proportion of the publisher's overall podcast catalogue covered by the sponsor, expressed as a float between 0 and 1. |
| `data[].episode_reach` | Total count of unique episodes across the publisher's shows where the sponsor was detected. |
| `data[].last_seen_at` | ISO 8601 UTC timestamp of the most recent advertisement detected for this sponsor on the publisher's shows. |

### Notes

- Results can be sorted by 'ad_count', 'podcast_coverage', or 'episode_reach' using the sort parameter.
- Use 'cursor' from the response to paginate through results, repeating the initial filter parameters alongside it.
- To look up the publisher metadata prior to running this query, use [particle/podcasts-publisher](/apis/particle/podcasts-publisher).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-publisher-sponsors.json`](../../../catalog/models/particle/advertising-publisher-sponsors.json) · Store page: https://www.sandbase.ai/model/particle/advertising-publisher-sponsors
