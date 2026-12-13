# Particle Podcasts Episodes Timeseries API: pricing, parameters and code examples

`particle/podcasts-episodes-timeseries` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Use for a trend rather than a list: how often a person appeared by month, how a show's output changed, how many episodes discussed a term each week.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episodes-timeseries"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episodes-timeseries', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-episodes-timeseries", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-episodes-timeseries", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/podcasts-episodes-timeseries` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `role` | string |  | How the entity must relate to the episode: a speaking role, speaker for any speaking role, or mention for being talked about.  |
| `interval` | string |  | Bucket width. Weeks start on Monday; all buckets are UTC-aligned.  |
| `language` | string |  | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA.  |
| `entity_id` | string |  | Episodes featuring this entity as a speaker or a mention, by slug (elon-musk, openai) or id.  |
| `person_id` | string |  | Episodes where this person speaks, by person slug, entity slug or id. Works when the speaker has no knowledge-graph entity.  |
| `company_id` | string |  | Episodes featuring this company, by slug, domain or id.  |
| `podcast_id` | string |  | Restrict to one show, by slug, id or Apple collection id.  |
| `max_duration` | number |  | Maximum length in seconds.  |
| `min_duration` | number |  | Minimum length in seconds.  |
| `fully_ingested` | boolean |  | Only episodes that reached the terminal ingestion milestone.  |
| `has_transcript` | boolean |  | Only episodes with a completed transcript.  |
| `keyword_search` | string |  | Count episodes whose transcripts contain these terms (quoted phrases exact). Adds per-bucket mention_count. Not combinable with semantic_search.  |
| `published_after` | string |  | Only episodes published after this ISO 8601 date or date-time.  |
| `semantic_search` | string |  | Count episodes whose transcripts match this meaning, at the search endpoint's threshold. Requires published_after. Not combinable with keyword_search.  |
| `published_before` | string |  | Only episodes published before this ISO 8601 date or date-time.  |

## Details

The Particle Podcasts Episodes Timeseries API returns aggregated episode frequency data grouped into zero-filled UTC time buckets alongside aggregate range totals. Calls require at least one primary filter: podcast_id, entity_id, person_id, company_id, keyword_search, or semantic_search. It is designed to track publishing volume and subject trends over time without fetching and paginating individual episode records.

### Use cases

- Track the monthly publishing volume and cadence changes of a specific podcast show.
- Monitor weekly spikes in podcast discussions mentioning a specific brand or company.
- Quantify the appearance frequency of a guest speaker across different shows over quarters.
- Analyze historical trends in episodes discussing a target keyword or phrase.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episodes-timeseries" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `podcast_id` | string | No | Restrict to one show, by slug, id or Apple collection id. |
| `entity_id` | string | No | Episodes featuring this entity as a speaker or a mention, by slug (elon-musk, openai) or id. |
| `person_id` | string | No | Episodes where this person speaks, by person slug, entity slug or id. Works when the speaker has no knowledge-graph entity. |
| `company_id` | string | No | Episodes featuring this company, by slug, domain or id. |
| `role` | string | No | How the entity must relate to the episode: a speaking role, speaker for any speaking role, or mention for being talked about. |
| `keyword_search` | string | No | Count episodes whose transcripts contain these terms (quoted phrases exact). Adds per-bucket mention_count. Not combinable with semantic_search. |
| `semantic_search` | string | No | Count episodes whose transcripts match this meaning, at the search endpoint's threshold. Requires published_after. Not combinable with keyword_search. |
| `published_after` | string | No | Only episodes published after this ISO 8601 date or date-time. |
| `published_before` | string | No | Only episodes published before this ISO 8601 date or date-time. |
| `interval` | string | No | Bucket width. Weeks start on Monday; all buckets are UTC-aligned. |
| `language` | string | No | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA. |
| `has_transcript` | boolean | No | Only episodes with a completed transcript. |
| `fully_ingested` | boolean | No | Only episodes that reached the terminal ingestion milestone. |
| `min_duration` | number | No | Minimum length in seconds. |
| `max_duration` | number | No | Maximum length in seconds. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "d86e2b4266b3d9b47bdc443b939d88b10609cfcaa3a702e41f0ed78732137720",
      "capability": "podcasts/episodes/timeseries",
      "error": {
        "code": "missing_option",
        "message": "podcasts/episodes/timeseries requires one of entity_id or person_id or company_id or podcast_id or keyword_search or semantic_search.",
        "status": 400
      },
      "feedbackRef": "a_NKmoK_8P1",
      "feedbackToken": "v1.WyJkODZlMmI0MjY2YjNkOWI0N2JkYzQ0M2I5MzlkODhiMTA2MDljZmNhYTNhNzAyZTQxZjBlZDc4NzMyMTM3NzIwIiwicGFydGljbGUiLCJwb2RjYXN0cy9lcGlzb2Rlcy90aW1lc2VyaWVzIiwxNzk3MT...",
      "provider": "particle"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | Array containing provider execution results, payload data, or error details. |
| `alexandria[].alexandriaId` | Unique request transaction identifier string. |
| `alexandria[].capability` | The specific capability name invoked for the query (podcasts/episodes/timeseries). |
| `alexandria[].error.code` | Machine-readable error identifier indicating the failure reason, such as missing_option. |
| `alexandria[].error.message` | Text explanation describing why the request failed and detailing required filter parameters. |
| `alexandria[].error.status` | HTTP status code integer associated with the error response, such as 400. |
| `alexandria[].feedbackRef` | Short reference string used to trace queries for debugging and feedback. |
| `alexandria[].provider` | Name of the underlying service provider handling the timeseries query. |

### Notes

- Requests must include at least one of entity_id, person_id, company_id, podcast_id, keyword_search, or semantic_search.
- The keyword_search and semantic_search parameters are mutually exclusive, and semantic_search requires setting published_after.
- Time intervals group data into UTC-aligned buckets; when using week, buckets start on Monday.
- To retrieve episode details and transcripts instead of timeseries counts, use [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search) or [particle/podcasts-episodes-list](/apis/particle/podcasts-episodes-list).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episodes-timeseries.json`](../../../catalog/models/particle/podcasts-episodes-timeseries.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episodes-timeseries
