# Particle Podcasts Episodes Search API: pricing, parameters and code examples

`particle/podcasts-episodes-search` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use to find podcast episodes and conversations that discussed a topic, such as podcast conversations about AI agents, by searching what was said in the transcripts.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episodes-search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episodes-search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-episodes-search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-episodes-search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/podcasts-episodes-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `role` | string |  | How the entity must relate to the episode: a speaking role, speaker for any speaking role, or mention for being talked about.  |
| `sort` | string |  | relevance (default) or recency.  |
| `type` | string |  | Only segments of this type.  |
| `limit` | number |  | Maximum records to return.  |
| `since` | string |  | Only segments from episodes published after this date.  |
| `until` | string |  | Only segments from episodes published on or before this date. A bare date covers the whole day.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `context` | number |  | Lines of surrounding dialogue around each matched line. Widen this instead of fetching the transcript.  |
| `language` | string |  | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA.  |
| `entity_id` | string |  | Restrict to episodes featuring this entity, by slug or id. Ranking still comes from the search terms.  |
| `company_id` | string |  | Restrict to episodes featuring this company, by slug, domain or id.  |
| `episode_id` | string |  | Restrict to one episode, by slug or id.  |
| `podcast_id` | string |  | Restrict to one show, by slug, id or Apple collection id.  |
| `entity_type` | string |  | Restrict to episodes that mention any entity of this category slug (company, school, book). Not combinable with role.  |
| `keyword_match` | string |  | How unquoted keyword terms apply: required filters to segments containing every term (and constrains a hybrid query to their intersection); ranked lets them only boost.  |
| `keyword_search` | string |  | Exact tokens or phrases to match in the transcript, ranked BM25. Use for tickers, drug names, product codes. Wrap a phrase in double quotes to require it contiguously.  |
| `semantic_search` | string |  | What was talked about, in your own words. Paraphrase-tolerant, so it finds dialogue that means this without containing these exact words. Describe a topic, not a name: for a person or company use entity_id or…  |

## Details

This API searches podcast transcript segments using natural language topics or exact keywords and returns matching dialogue windows with episode metadata. It requires search text such as a semantic query or keyword string, with optional filters for entities, shows, speakers, and date ranges. It acts as an entry point for discovering episode identifiers and segment timestamps across spoken audio content.

### Use cases

- Find podcast episodes where hosts or guests discuss a concept like AI agents without needing exact keyword matches.
- Locate the precise timestamp and audio clip where a specific topic was addressed within a known show.
- Extract surrounding dialogue lines around search matches to review conversational context without retrieving full transcripts.
- Identify episode identifiers for shows that featured discussions on a target subject within a specified date window.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episodes-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"semantic_search": "AI agents"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `semantic_search` | string | No | What was talked about, in your own words. Paraphrase-tolerant, so it finds dialogue that means this without containing these exact words. Describe a topic, not a name: for a person or company use entity_id or podcasts/mentions. |
| `keyword_search` | string | No | Exact tokens or phrases to match in the transcript, ranked BM25. Use for tickers, drug names, product codes. Wrap a phrase in double quotes to require it contiguously. |
| `keyword_match` | string | No | How unquoted keyword terms apply: required filters to segments containing every term (and constrains a hybrid query to their intersection); ranked lets them only boost. |
| `entity_id` | string | No | Restrict to episodes featuring this entity, by slug or id. Ranking still comes from the search terms. |
| `entity_type` | string | No | Restrict to episodes that mention any entity of this category slug (company, school, book). Not combinable with role. |
| `company_id` | string | No | Restrict to episodes featuring this company, by slug, domain or id. |
| `episode_id` | string | No | Restrict to one episode, by slug or id. |
| `podcast_id` | string | No | Restrict to one show, by slug, id or Apple collection id. |
| `type` | string | No | Only segments of this type. |
| `role` | string | No | How the entity must relate to the episode: a speaking role, speaker for any speaking role, or mention for being talked about. |
| `language` | string | No | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA. |
| `since` | string | No | Only segments from episodes published after this date. |
| `until` | string | No | Only segments from episodes published on or before this date. A bare date covers the whole day. |
| `sort` | string | No | relevance (default) or recency. |
| `context` | number | No | Lines of surrounding dialogue around each matched line. Widen this instead of fetching the transcript. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCa",
  "data": [
    {
      "episode": {
        "id": "5sanMvmyPUKodz4v58Vfvp",
        "podcast": {
          "id": "6m7HX1GioaIuxCzQNqcSD5",
          "image_url": "https://img.transistorcdn.com/AKbQjnYbCNDgF_frZ_Hpi8tkLS7aZezqecpWn6o-Rh8/rs:fill:0:0:1/w:1400/h:1400/q:60/mb:500000/aHR0cHM6Ly9pbWct/dXBsb2FkLXByb2R1/Y3Rpb2...",
          "slug": "programming-tech-brief-by-hackernoon",
          "title": "Programming Tech Brief By HackerNoon"
        },
        "published_at": "2026-06-15T16:00:56Z",
        "slug": "how-to-build-ai-powered-kubernetes-operators-for-troubleshooting-scaling-and",
        "title": "How to Build AI-Powered Kubernetes Operators for Troubleshooting, Scaling, and Incident Response",
        "web_url": "https://radar.particle.pro/podcasts/programming-tech-brief-by-hackernoon/episodes/how-to-build-ai-powered-kubernetes-operators-for-troubleshooting-scaling-and"
      },
      "match": {
        "relevance_score": 0.6238416433334351,
        "source": "semantic"
      },
      "segment": {
        "audio_url": "https://cdn.particle.pro/podcast/episode/c1374f9b-245d-4770-bd00-5c745b8408cd/segment/audio/b043958a-cb54-4a82-879f-29fa2ebd0cf1.mp3",
        "description": "Breaks down an AI agent’s architecture, inputs, outputs, and the systems it can connect to for Kubernetes operations.",
        "duration_seconds": 28.809,
        "end_line": 27,
        "end_seconds": 161.269,
        "id": "5MbXCoaxpQrgZ2vfVAqKFV",
        "number": 4,
        "start_line": 23,
        "start_seconds": 132.46,
        "summary": "Difference between chatbots and agents\nComponents: LLM, sensors, memory, decision logic\nPotential integrations: Kubernetes API, Prometheus, GitHub, Slack\nHig...",
        "title": "What Makes an AI Agent Different",
        "type": "TOPIC_DISCUSSION",
        "url": "https://radar.particle.pro/podcasts/programming-tech-brief-by-hackernoon/episodes/how-to-build-ai-powered-kubernetes-operators-for-troubleshooting-scaling-an..."
      },
      "speakers": [
        {
          "name": "Artificial Intelligence",
          "person": {
            "id": "5B5sPG8VfQqeYmZGZg40fo",
            "image_url": "https://cdn.particle.pro/headshots/3F2qvW17wRQOrFS3GUA4sEUq8dY.jpg",
            "name": "Artificial Intelligence",
            "slug": "artificial-intelligence"
          },
          "role": "NARRATOR",
          "speaking_duration_seconds": 542.164999944
        }
      ],
      "url": "https://radar.particle.pro/podcasts/programming-tech-brief-by-hackernoon/episodes/how-to-build-ai-powered-kubernetes-operators-for-troubleshooting-scaling-an...",
      "windows": [
        {
          "end_seconds": 161.269,
          "lines": [
            {
              "end_seconds": 137.5,
              "is_match": true,
              "number": 23,
              "role": "NARRATOR",
              "speaker": "Artificial Intelligence",
              "speaker_statement_characteristics": {
                "certainty": "neutral",
                "sentiment": "neutral",
                "specificity": "neutral",
                "temporal_orientation": "present"
              },
              "start_seconds": 132.46,
              "text": "What makes an AI agent different? Many organizations already use AI-enabled chatbots."
            }
          ],
          "start_seconds": 132.46,
          "url": "https://radar.particle.pro/podcasts/programming-tech-brief-by-hackernoon/episodes/how-to-build-ai-powered-kubernetes-operators-for-troubleshooting-scaling-an..."
        }
      ]
    }
  ],
  "has_more": true,
  "segment_types": [
    "TOPIC_DISCUSSION"
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | Opaque pagination token to pass in subsequent requests to retrieve the next page of results. |
| `data[].episode.id` | Unique identifier for the podcast episode containing the match. |
| `data[].episode.published_at` | Publication date and time of the episode in ISO 8601 UTC format. |
| `data[].match.relevance_score` | Numerical score indicating how closely the segment matches the search query. |
| `data[].segment.start_seconds` | Starting time offset of the topic segment, measured in seconds from the start of the episode. |
| `data[].segment.audio_url` | Direct URL to the audio file snippet for the matched segment. |
| `data[].speakers[].role` | Role of the speaker during the segment, such as NARRATOR or guest. |
| `data[].windows[].lines[].text` | Transcribed dialogue text for an individual line within the conversational window. |
| `data[].windows[].lines[].is_match` | Boolean flag indicating whether this specific line directly matched the search criteria. |

### Notes

- Paginate across results by passing the string from `cursor` into the next request while preserving all other filter parameters.
- Adjust the `context` parameter to expand or contract the number of dialogue lines surrounding each match instead of fetching entire episode transcripts.
- Use `episode.id` with [particle/podcasts-episode](/apis/particle/podcasts-episode) to fetch episode-level streaming audio and full web URLs, which are omitted from search results.
- For tracking every line spoken about a specific person or brand, use [particle/podcasts-mentions](/apis/particle/podcasts-mentions) rather than general topic search.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episodes-search.json`](../../../catalog/models/particle/podcasts-episodes-search.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episodes-search
