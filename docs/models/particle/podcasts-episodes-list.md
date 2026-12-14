# Particle Podcasts Episodes List API: pricing, parameters and code examples

`particle/podcasts-episodes-list` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use for episode-level filtering without dialogue: every episode a person spoke on, every episode featuring a company, a show's episodes in a date range, episodes in a language.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episodes-list"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episodes-list', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-episodes-list", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-episodes-list", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/podcasts-episodes-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `role` | string |  | How the entity must relate to the episode: a speaking role, speaker for any speaking role, or mention for being talked about.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `language` | string |  | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA.  |
| `entity_id` | string |  | Episodes featuring this entity as a speaker or a mention, by slug (elon-musk, openai) or id.  |
| `person_id` | string |  | Episodes where this person speaks, by person slug, entity slug or id. Works when the speaker has no knowledge-graph entity.  |
| `company_id` | string |  | Episodes featuring this company, by slug, domain or id.  |
| `podcast_id` | string |  | Restrict to one show, by slug, id or Apple collection id.  |
| `max_duration` | number |  | Maximum length in seconds.  |
| `min_duration` | number |  | Minimum length in seconds.  |
| `fully_ingested` | boolean |  | Only episodes that reached the terminal ingestion milestone.  |
| `has_transcript` | boolean |  | Only episodes with a completed transcript.  |
| `published_after` | string |  | Only episodes published after this ISO 8601 date or date-time.  |
| `published_before` | string |  | Only episodes published before this ISO 8601 date or date-time.  |

## Details

Returns a chronologically ordered list of full podcast episode records sorted newest first. The endpoint accepts optional filters including show, entity, person, company identifiers, publication date ranges, language codes, and transcript availability. When searching across the spoken dialogue itself rather than metadata, use [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search).

### Use cases

- Find all podcast episodes where a specific person or guest appeared as a speaker.
- Retrieve episodes that mention a particular company across all indexed shows.
- List all episodes released by a specific podcast within a given date window.
- Filter episodes by primary language code to build localized audio libraries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episodes-list" \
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
| `published_after` | string | No | Only episodes published after this ISO 8601 date or date-time. |
| `published_before` | string | No | Only episodes published before this ISO 8601 date or date-time. |
| `language` | string | No | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA. |
| `has_transcript` | boolean | No | Only episodes with a completed transcript. |
| `fully_ingested` | boolean | No | Only episodes that reached the terminal ingestion milestone. |
| `min_duration` | number | No | Minimum length in seconds. |
| `max_duration` | number | No | Maximum length in seconds. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "audio_url": "https://cdn.particle.pro/url/media/74f42c41-6c72-45dd-927e-600534239723/ea12c42ef54a9e6af828d9b3d9a974f68955cee7527c938681f0cf1cfb7e8e04",
      "description": "James gives full credit to Havertz, Tzolis, Bruno Guimaraes & Martin Odegaard after they all played a big part in Arsenal's win having had weeks of criticism...",
      "duration_seconds": 1211.924897958,
      "entity_count": 39,
      "explicit": false,
      "has_transcript": true,
      "id": "3YghED6frj1YbGrSP9GfGl",
      "language": "en",
      "podcast": {
        "id": "1y1TfWipIGOfQlcxhBihDl",
        "image_url": "https://cdn.particle.pro/url/media/40aa9c83-535b-4241-88c3-5c4036ab75b1/fde0fb4021715dd4f5a64d4e7b7efdeaa339dd8feccc9014b31bc28c09878918",
        "slug": "the-goonerverse",
        "title": "The Goonerverse Podcast"
      },
      "published_at": "2026-12-13T16:47:00Z",
      "segment_count": 11,
      "slug": "give-them-credit-arsenal-4-1-bournemouth",
      "speakers": [
        {
          "name": "James",
          "role": "HOST",
          "speaking_duration_seconds": 848.566999856
        }
      ],
      "title": "Give Them Credit! | Arsenal 4-1 Bournemouth",
      "topics": [
        {
          "ancestry_path": "cbYxV",
          "id": "4K6dD5X",
          "name": "Media",
          "slug": "media"
        }
      ],
      "transcript_status": "transcribed",
      "url": "https://traffic.megaphone.fm/COMG3672967674.mp3"
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque string used to fetch the subsequent page of results. |
| `has_more` | A boolean indicating whether additional records exist beyond the current page. |
| `data[].id` | The unique identifier string for the episode. |
| `data[].duration_seconds` | The total duration of the episode audio expressed in seconds. |
| `data[].published_at` | The publication timestamp of the episode in ISO 8601 UTC format. |
| `data[].has_transcript` | A boolean indicating whether a processed transcript is available for the episode. |
| `data[].podcast.id` | The unique identifier string for the podcast show hosting the episode. |
| `data[].speakers[].speaking_duration_seconds` | The cumulative speaking time for the speaker during the episode, measured in seconds. |
| `data[].topics[].name` | The human-readable category or topic assigned to the episode. |

### Notes

- Pagination is handled via the `cursor` field; pass the cursor string from the response along with the exact same filter parameters to fetch the next page.
- Date filters `published_after` and `published_before` accept ISO 8601 formatted strings (e.g., `YYYY-MM-DD` or `YYYY-MM-DDTHH:MM:SSZ`).
- Language filters expect ISO 639-1 primary subtags (such as `en` or `fr`), which automatically match regional variants like `fr-CA`.
- To retrieve individual full episode details or read the full text transcript, use [particle/podcasts-episode](/apis/particle/podcasts-episode) or [particle/podcasts-transcript](/apis/particle/podcasts-transcript).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episodes-list.json`](../../../catalog/models/particle/podcasts-episodes-list.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episodes-list
