# Particle Podcasts Episode Related API: pricing, parameters and code examples

`particle/podcasts-episode-related` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use for who else covered this: the same story or subject on other shows, optionally within a week of the episode.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episode-related", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episode-related', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-episode-related", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-episode-related", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-episode-related` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `include` | string |  | Pass basis to attach the signals behind each match: content similarity, shared entities, topics, news story, guests, and days apart.  |
| `same_podcast` | boolean |  | Admit episodes of the same show. Off by default: a show's own episodes are its episode list.  |
| `published_within_days` | number |  | Only episodes published within this many days of the query episode, either side. A short window (7 to 30) answers who else covered this story.  |

## Details

This API returns podcast episodes from other shows that cover the same story or topic as a specified episode, ranked by relevance. It requires an episode identifier or slug and accepts optional parameters to filter by publication window, include episodes from the same show, and return scoring signals.

### Use cases

- Identify how different podcast shows covered the same news story within a few days of each other.
- Power related-content recommendation widgets on episode detail pages.
- Track alternative viewpoints or follow-ups across the podcast ecosystem on a specific subject.
- Inspect the underlying matching signals, such as shared entities, topics, or guests, across related episodes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episode-related" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id. |
| `same_podcast` | boolean | No | Admit episodes of the same show. Off by default: a show's own episodes are its episode list. |
| `published_within_days` | number | No | Only episodes published within this many days of the query episode, either side. A short window (7 to 30) answers who else covered this story. |
| `include` | string | No | Pass basis to attach the signals behind each match: content similarity, shared entities, topics, news story, guests, and days apart. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "1aaa370e87741b46b596cb8831ecbb397ea8e10f591f5ff2aec546c42a9eef28",
      "capability": "podcasts/episode/related",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "acZ5ch8iRef",
      "feedbackToken": "v1.WyIxYWFhMzcwZTg3NzQxYjQ2YjU5NmNiODgzMWVjYmIzOTdlYThlMTBmNTkxZjVmZjJhZWM1NDZjNDJhOWVlZjI4IiwicGFydGljbGUiLCJwb2RjYXN0cy9lcGlzb2RlL3JlbGF0ZWQiLDE3OTcxODA5MT...",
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
      "providerRequestId": "89e1f6e9-20da-4fc2-b855-fb904eb368d5"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique tracking identifier for the processed request. |
| `alexandria[].capability` | The specific capability invoked for the request, such as podcasts/episode/related. |
| `alexandria[].provider` | The name of the data provider executing the query. |
| `alexandria[].providerRequestId` | Identifier generated by the provider for tracing this specific request. |
| `alexandria[].error.code` | Machine-readable error string, such as not_found when an invalid episode identifier is passed. |
| `alexandria[].error.message` | Plain text description of the error and instructions for resolving it. |
| `alexandria[].error.status` | HTTP status code representing the error state (e.g., 404). |

### Notes

- Input IDs must be episode slugs or IDs retrieved from search endpoints like [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search); show slugs will return a not_found error.
- By default, episodes from the same show are excluded; set same_podcast to true to include them.
- Pass include set to basis to inspect match signals such as content similarity, shared entities, topics, and shared guests.
- Results can be paginated using the opaque cursor string returned from previous pages alongside the limit parameter.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episode-related.json`](../../../catalog/models/particle/podcasts-episode-related.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episode-related
