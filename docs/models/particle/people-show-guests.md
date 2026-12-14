# Particle People Show Guests API: pricing, parameters and code examples

`particle/people-show-guests` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use for who has been on a show and how often.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/people-show-guests", "id": "the-daily"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/people-show-guests', {'id': 'the-daily'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/people-show-guests", {
  "id": "the-daily"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/people-show-guests", sandbase.Params{
	"id": "the-daily",
})
```

Same call via the path form: `POST /v1/api/particle/people-show-guests` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

This API returns a list of identified guests who have appeared on a specified podcast show, aggregated by individual. Each guest record includes total appearance counts on the show, overall podcast appearances, initial and latest appearance timestamps, and standardized expertise classifications. It requires a show identifier and supports optional cursor-based pagination parameters.

### Use cases

- Audit guest frequency to identify recurring contributors and regulars on a specific show.
- Evaluate the career seniority and occupational domains of people interviewed by a program.
- Determine the first and most recent appearance dates of commentators on a series.
- Check whether an expert has previously been interviewed on a show before pitching a new appearance.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/people-show-guests" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "the-daily"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "appearance_count": 82,
      "distinct_podcasts": 11,
      "expertise": {
        "fields": [
          {
            "code": "480702",
            "level": 3,
            "parent_code": "4807",
            "slug": "constitutional-law",
            "standard": "anzsrc_for_2020",
            "title": "Constitutional law"
          }
        ],
        "occupations": [
          {
            "code": "27-3023",
            "established": true,
            "level": 2,
            "parent_code": "27-0000",
            "practicing": true,
            "slug": "news-analysts-reporters-and-journalists",
            "standard": "soc_2018",
            "title": "News Analysts, Reporters, and Journalists"
          }
        ],
        "seniority": "senior",
        "standing": "established"
      },
      "first_appearance_at": "2017-02-01T10:18:28Z",
      "id": "51GxJMAI5nsaXeybpHp4Pa",
      "last_appearance_at": "2026-12-13T11:00:00Z",
      "name": "Adam Liptak",
      "slug": "adam-liptak"
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].id` | Unique identifier for the guest. |
| `data[].name` | Full name of the guest. |
| `data[].appearance_count` | Total number of recorded episodes the person has appeared on for this specific show. |
| `data[].distinct_podcasts` | Total count of different podcast shows the person has appeared on across the catalog. |
| `data[].first_appearance_at` | ISO 8601 timestamp representing the guest's earliest recorded episode appearance on this show. |
| `data[].last_appearance_at` | ISO 8601 timestamp representing the guest's most recent recorded episode appearance on this show. |
| `data[].expertise.seniority` | Standardized career level designation for the individual, such as senior or distinguished. |
| `data[].expertise.occupations[].title` | Standardized occupation title mapped to the person under SOC taxonomy standards. |
| `cursor` | Opaque pagination token to supply in the next request to fetch the following page of records. |
| `has_more` | Boolean flag indicating whether more guest records are available to fetch. |

### Notes

- The id parameter accepts a Particle ID, a numeric Apple collection ID, or a show slug; slugs must be sourced directly from API responses, as manually constructed slugs result in 404 errors.
- Pagination uses opaque cursor tokens; keep the same request parameters when passing a cursor to retrieve subsequent pages.
- To retrieve suggested future booking candidates rather than past guest history, use [particle/people-show-recommended-guests](/apis/particle/people-show-recommended-guests).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/people-show-guests.json`](../../../catalog/models/particle/people-show-guests.json) · Store page: https://www.sandbase.ai/model/particle/people-show-guests
