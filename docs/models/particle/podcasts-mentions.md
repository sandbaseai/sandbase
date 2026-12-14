# Particle Podcasts Mentions API: pricing, parameters and code examples

`particle/podcasts-mentions` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use for every line of dialogue about one person or company across podcasts: the read-everything-about-X call.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-mentions"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-mentions', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-mentions", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-mentions", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/podcasts-mentions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `role` | string |  | Constrain how the entity participates.  |
| `sort` | string |  | recency (default), popularity of the parent show, or favorites.  |
| `limit` | number |  | Episodes per page; each episode's full set of windows arrives in one page.  |
| `since` | string |  | Only episodes published after this date.  |
| `until` | string |  | Only episodes published before this date.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `language` | string |  | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA.  |
| `entity_id` | string |  | Entity slug (sam-altman) or id. A person slug also resolves; a person without a linked entity falls back to name matching.  |
| `company_id` | string |  | Company slug, domain or id; resolves to its linked entity or falls back to name matching.  |
| `episode_id` | string |  | Only mentions inside one episode.  |
| `podcast_id` | string |  | Only mentions inside one show.  |
| `include_ads` | boolean |  | Include mentions inside ad reads, which are excluded by default.  |
| `publisher_id` | string |  | Only mentions on one publisher's shows, by slug or id.  |
| `context_lines` | number |  | Surrounding dialogue lines around each mention.  |

## Details

The Particle Podcasts Mentions API returns dialogue windows across podcast episodes where a specified entity or company is mentioned, ordered newest first. Requests require an identifier such as an entity_id or company_id to resolve the subject. Each result groups all mention windows within an episode, flagging individual spoken lines and providing surrounding dialogue context.

### Use cases

- Track every spoken mention of an executive or public figure across global podcasts.
- Monitor brand sentiment and competitor discussions by analyzing context windows around company mentions.
- Extract exact audio timestamps and transcript lines where a specific person is referenced.
- Audit earned media coverage across specific publishers or shows for media monitoring reports.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-mentions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "sam-altman"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `entity_id` | string | No | Entity slug (sam-altman) or id. A person slug also resolves; a person without a linked entity falls back to name matching. |
| `company_id` | string | No | Company slug, domain or id; resolves to its linked entity or falls back to name matching. |
| `podcast_id` | string | No | Only mentions inside one show. |
| `publisher_id` | string | No | Only mentions on one publisher's shows, by slug or id. |
| `episode_id` | string | No | Only mentions inside one episode. |
| `role` | string | No | Constrain how the entity participates. |
| `sort` | string | No | recency (default), popularity of the parent show, or favorites. |
| `include_ads` | boolean | No | Include mentions inside ad reads, which are excluded by default. |
| `language` | string | No | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA. |
| `since` | string | No | Only episodes published after this date. |
| `until` | string | No | Only episodes published before this date. |
| `context_lines` | number | No | Surrounding dialogue lines around each mention. |
| `limit` | number | No | Episodes per page; each episode's full set of windows arrives in one page. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "s.1hwwoMp5pYNJmmuGQwZHnsJdhDt0sefdthUI",
  "data": [
    {
      "episode": {
        "id": "5xmKQ7fHG5fT6mzTkXmlQ7",
        "podcast": {
          "best_rank": {
            "captured_at": "2026-12-13T18:44:37.487254Z",
            "category_slug": "daily-news",
            "chart_type": "top_podcasts",
            "country": "bh",
            "rank": 3,
            "source": "apple"
          },
          "id": "s8vKibXeM6FnJIZ8o4A2G",
          "image_url": "https://cdn.particle.pro/url/media/1cb18c3f-3043-51f6-83a8-b8684ac7a174/3c24849caeb5e6fbc02f4ef9a8552b6c668a34109b07b44a7d11179e7a212085",
          "popularity": 0.9612749478701221,
          "publisher": {
            "id": "7hHo4krMNR6BY16S93pNj2",
            "name": "Bloomberg",
            "slug": "bloomberg"
          },
          "slug": "bloomberg-news-now",
          "title": "Bloomberg News Now"
        },
        "published_at": "2026-12-14T14:58:53Z",
        "slug": "stocks-rise-ahead-of-busy-week-world-leaders-gather-for-g-20",
        "title": "Stocks Rise Ahead of Busy Week, World Leaders Gather for G-20",
        "web_url": "https://radar.particle.pro/podcasts/bloomberg-news-now/episodes/stocks-rise-ahead-of-busy-week-world-leaders-gather-for-g-20"
      },
      "mention_count": 1,
      "mention_variants": [
        "Sam Altman"
      ],
      "speakers": [
        {
          "expertise": {
            "occupations": [
              {
                "code": "27-3011",
                "established": true,
                "level": 2,
                "parent_code": "27-0000",
                "practicing": true,
                "slug": "broadcast-announcers-and-radio-disc-jockeys",
                "standard": "soc_2018",
                "title": "Broadcast Announcers and Radio Disc Jockeys"
              }
            ],
            "seniority": "senior",
            "standing": "established"
          },
          "name": "Karen Moscow",
          "person": {
            "description": "Karen Moskow is a news and business anchor for Bloomberg Radio, co-hosting the daily Bloomberg Daybreak: US Edition podcast and Bloomberg News Now.",
            "id": "7XbjkK83f4dGt4Wf7ZyOH",
            "name": "Karen Moscow",
            "slug": "karen-moscow"
          },
          "role": "HOST",
          "speaking_duration_seconds": 243.35299998
        }
      ],
      "windows": [
        {
          "end_seconds": 336.102,
          "lines": [
            {
              "end_seconds": 292.042,
              "number": 54,
              "role": "HOST",
              "speaker": "Karen Moscow",
              "start_seconds": 287.3,
              "text": "The move to start an inquiry into the October 7th attacks was long resisted by Netanyahu."
            }
          ],
          "segment": {
            "id": "3hwqrm7yUJMmzke3C1uhsP",
            "title": "Bloomberg News Now",
            "type": "INTRO"
          },
          "start_seconds": 287.3,
          "url": "https://radar.particle.pro/podcasts/bloomberg-news-now/episodes/stocks-rise-ahead-of-busy-week-world-leaders-gather-for-g-20?t=287.3"
        }
      ]
    }
  ],
  "entity": {
    "description": "CEO of OpenAI",
    "id": "17PzxG1t12xzno",
    "image_url": "https://cdn.particle.pro/url/media/kge/m/02kx06l/41324019e5588107d24f93ce61e009f1742d1b57ba2ef0d1e3a5153c95778a42",
    "name": "Sam Altman",
    "slug": "sam-altman",
    "type": {
      "name": "Person",
      "slug": "person"
    },
    "wikipedia_url": "https://en.wikipedia.org/wiki/Sam_Altman"
  },
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque pagination token to pass in subsequent requests to retrieve the next page of results. |
| `data[].episode.id` | The unique identifier of the podcast episode containing the mentions. |
| `data[].episode.published_at` | The publication timestamp of the episode in ISO 8601 UTC format. |
| `data[].mention_count` | The total number of times the target entity was mentioned within the episode. |
| `data[].mention_variants` | An array of text variations and surface forms detected in speech that matched the target entity. |
| `data[].speakers[].role` | The role of the speaker in the episode, such as HOST or GUEST. |
| `data[].windows[].start_seconds` | The start time of the dialogue mention window, measured in seconds from the beginning of the audio. |
| `data[].windows[].lines[].is_mention` | A boolean indicating whether this specific line of dialogue directly mentions the target entity. |
| `data[].windows[].lines[].matched_terms` | The exact terms within the line that triggered the entity match. |
| `data[].windows[].lines[].text` | The transcribed spoken text for the dialogue line. |

### Notes

- Resolve person or company slugs using [particle/entities-search](/apis/particle/entities-search) before querying this endpoint; unlinked entries fall back to name matching.
- To search for general topics or exact spoken phrases rather than resolved entities, use [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search).
- Pagination uses opaque cursors returned in the cursor field; repeat the original query parameters alongside cursor to fetch subsequent pages.
- Mentions inside advertisement segments are excluded by default unless include_ads is set to true.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-mentions.json`](../../../catalog/models/particle/podcasts-mentions.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-mentions
