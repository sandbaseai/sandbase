# Particle Advertising Show Sponsors API: pricing, parameters and code examples

`particle/advertising-show-sponsors` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for every advertiser on one show with counts and recency, or one company's brands on it.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-show-sponsors", "id": "the-daily"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-show-sponsors', {'id': 'the-daily'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-show-sponsors", {
  "id": "the-daily"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-show-sponsors", sandbase.Params{
	"id": "the-daily",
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

This API returns the list of commercial sponsors that have advertised on a specific podcast, ordered from most ads to least. It requires a podcast identifier and supports filtering by parent company ID or episode release date range.

### Use cases

- Audit all commercial sponsors and total ad frequencies across a podcast's episode archive.
- Track which brand subsidiaries of a specific parent company have run ads on a show.
- Identify active advertisers on a podcast within a designated date window.
- Measure advertiser retention by comparing total episode counts against the last seen ad timestamp.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-show-sponsors" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "the-daily"}'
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
  "cursor": "r.4gfFCT",
  "data": [
    {
      "ad_count": 3346,
      "episode_count": 1515,
      "last_seen_at": "2026-10-19T09:45:00Z",
      "sponsor": {
        "company": {
          "domain": "youtube.com",
          "id": "youtube.com",
          "name": "YouTube",
          "slug": "youtube"
        },
        "id": "53KbadgcGwGHabDg5qDILd",
        "name": "YouTube Premium"
      }
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | Opaque pagination string to submit in subsequent requests to retrieve the next page. |
| `has_more` | Boolean indicating whether additional sponsor records exist past the current response. |
| `data[].ad_count` | Total count of ad spots detected for the sponsor on this show within the query window. |
| `data[].episode_count` | Number of distinct episodes on this show that contained ads from the sponsor. |
| `data[].last_seen_at` | ISO 8601 UTC timestamp representing the publish time of the most recent episode containing an ad for the sponsor. |
| `data[].sponsor.id` | Unique alphanumeric identifier for the sponsor brand. |
| `data[].sponsor.name` | Display name of the advertised sponsor brand. |
| `data[].sponsor.company.name` | Name of the parent company linked to the sponsor. |
| `data[].sponsor.company.domain` | Primary website domain for the sponsor's parent company. |

### Notes

- The `id` parameter accepts a Particle ID, an Apple collection ID, or a podcast slug retrieved from endpoints like [podcasts-search](/apis/particle/podcasts-search); constructed slugs return a 404.
- Network promotional spots are excluded from ad and episode counts.
- Use `since` and `until` with ISO 8601 dates or date-times to constrain query volume on long-running podcasts.
- Pagination is cursor-based; when `has_more` is true, pass the returned `cursor` value with identical filter parameters to fetch the next set of results.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-show-sponsors.json`](../../../catalog/models/particle/advertising-show-sponsors.json) · Store page: https://www.sandbase.ai/model/particle/advertising-show-sponsors
