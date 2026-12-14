# Particle Podcasts Episodes Timeseries API: pricing, parameters and code examples

`particle/podcasts-episodes-timeseries` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use for a trend rather than a list: how often a person appeared by month, how a show's output changed, how many episodes discussed a term each week.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Zero-filled UTC buckets under buckets, with range totals beside them at the top level. Totals: total_episodes, distinct_podcasts and, with a search term, total_mentions.

### When to use

Use for a trend rather than a list: how often a person appeared by month, how a show's output changed, how many episodes discussed a term each week. One call replaces paging the episode list per period.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "buckets": [
    {
      "start": "<start>",
      "count": 0,
      "mention_count": 0
    }
  ]
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episodes-timeseries.json`](../../../catalog/models/particle/podcasts-episodes-timeseries.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episodes-timeseries
