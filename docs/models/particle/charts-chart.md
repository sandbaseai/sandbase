# Particle Charts Chart API: pricing, parameters and code examples

`particle/charts-chart` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.1 per call · **Modes:** sync

Use for what podcasts are talking about most this week in one domain: the most-mentioned shows, films, games, teams or players, or the most-booked guests, with movement since last edition.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.1)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/charts-chart", "category": "all"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/charts-chart', {'category': 'all'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/charts-chart", {
  "category": "all"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/charts-chart", sandbase.Params{
	"category": "all",
})
```

Same call via the path form: `POST /v1/api/particle/charts-chart` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | rank as published, or acceleration to reorder by each entry's growth multiple, fastest first.  |
| `limit` | number |  | Ranked entries to return from rank 1 down.  |
| `window` | string |  | Measurement window of the edition. Composite charts (all, all-entertainment, all-sports) post 7d only.  |
| `include` | string |  | Optional sections, comma-separated: timeseries for each entry's daily history, driven_by for the entry whose coverage drives a derivative one.  |
| `category` | string | yes | Chart identifier from charts/list, for example all, tv-series, movies, video-games, guests.  |

## Details

This API returns the latest edition of a podcast topic or entity chart, including ranked entries, historical movement, volume metrics, and representative audio quotes. It requires a category identifier, with optional parameters to control time windows, result limits, sorting logic, and supplemental data sections.

### Use cases

- Display the top-trending people, shows, or events mentioned across podcasts over the past week.
- Track week-over-week rank changes and growth acceleration multiples for specific cultural entities.
- Retrieve verifiable podcast quotes and episode timestamps explaining why an entity is trending.
- Sort charts by acceleration to spot breakout topics before they reach peak mention volume.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/charts-chart" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category": "all"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | Yes | Chart identifier from charts/list, for example all, tv-series, movies, video-games, guests. |
| `window` | string | No | Measurement window of the edition. Composite charts (all, all-entertainment, all-sports) post 7d only. |
| `limit` | number | No | Ranked entries to return from rank 1 down. |
| `sort` | string | No | rank as published, or acceleration to reorder by each entry's growth multiple, fastest first. |
| `include` | string | No | Optional sections, comma-separated: timeseries for each entry's daily history, driven_by for the entry whose coverage drives a derivative one. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "category_name": "All Entities",
  "category_slug": "all",
  "computed_at": "2026-12-13T10:03:14.244245Z",
  "edition_date": "2026-12-13",
  "enriched_at": "2026-12-13T10:18:50.509348Z",
  "entries": [
    {
      "accel_multiple": 1.5681226898033112,
      "episode_count": 678,
      "mention_count": 2344,
      "movement": "up",
      "podcast_count": 464,
      "previous_episode_count": 26,
      "previous_mention_count": 40,
      "previous_podcast_count": 21,
      "previous_rank": 5,
      "rank": 1,
      "rank_change": 4,
      "signals": {
        "elevation_baseline": 2.365372907589364,
        "elevation_recent": 77.18624481316736,
        "state": "rising",
        "trend_baseline": 2.885698143162595,
        "trend_recent": 178.40846071520102
      },
      "subject": {
        "entity": {
          "description": "American singer-songwriter and guitarist",
          "id": "44RuOB5iFq6",
          "image_url": "https://cdn.particle.pro/url/media/kge/m/02h0j/935571521d124f2f3d3cd3876cfbe39101650b37eb6cdbd2a998e572612c38f4",
          "name": "Don McLean",
          "slug": "don-mclean",
          "type": {
            "name": "Person",
            "slug": "person"
          },
          "wikipedia_url": "https://en.wikipedia.org/wiki/Don_McLean"
        },
        "type": "entity"
      },
      "why": {
        "generated_at": "2026-12-13T10:18:36.14834Z",
        "quote": "Don McLean, the voice behind the iconic 1971 song American Pie, died yesterday at a California hospital at the age of 81.",
        "quote_end_seconds": 261.661,
        "quote_start_seconds": 253.013,
        "quote_url": "https://radar.particle.pro/podcasts/npr-news-now/episodes/3pm-et-december-11-the-latest-headlines-from-npr?t=253.1",
        "quote_window": [
          {
            "end_seconds": 247.189,
            "number": 40,
            "role": "CORRESPONDENT",
            "speaker": "Maria Godoy",
            "start_seconds": 232.78,
            "text": "This week, the Council of State and Territorial Epidemiologists released clear criteria for defining a measles death that can be used uniformly across the U...."
          }
        ],
        "source_episode": {
          "id": "6xuoIHO4BFqXWmWtOS7EhT",
          "podcast": {
            "id": "2fOBMY5H3okxfbLcmgbgfb",
            "image_url": "https://cdn.particle.pro/url/media/57a5f9a0-e04a-5e09-ad04-a4d0c5509933/dcebf0f876cc4afd013103591ce733551a4e0953a375f6f51f0b320325676e9f",
            "popularity": 0.9992744654517519,
            "slug": "npr-news-now",
            "title": "NPR News Now"
          },
          "published_at": "2026-12-11T20:09:27Z",
          "slug": "3pm-et-december-11-the-latest-headlines-from-npr",
          "title": "3pm ET, December 11 | The latest headlines from NPR",
          "web_url": "https://radar.particle.pro/podcasts/npr-news-now/episodes/3pm-et-december-11-the-latest-headlines-from-npr"
        },
        "source_episode_id": "6xuoIHO4BFqXWmWtOS7EhT",
        "source_episode_name": "3pm ET, December 11 | The latest headlines from NPR",
        "text": "Don McLean, the singer-songwriter behind \"American Pie,\" died at 81 of heart disease complications, with news reports on December 11.",
        "verifiable": true
      }
    }
  ],
  "methodology_version": 1,
  "source": "mentions",
  "status": "enriched",
  "window": "7d"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `category_slug` | The slug identifier for the chart category, such as "all". |
| `edition_date` | The publication date of the chart edition formatted as YYYY-MM-DD. |
| `entries[].rank` | The integer rank of the entry within the current edition, starting at 1. |
| `entries[].movement` | The directional rank movement compared to the prior edition, such as "up". |
| `entries[].accel_multiple` | The growth multiple indicating the rate of increase in mentions relative to the baseline. |
| `entries[].podcast_count` | The number of distinct podcasts that mentioned the subject during the measurement window. |
| `entries[].subject.entity.name` | The canonical name of the entity or subject featured in the chart entry. |
| `entries[].why.quote` | A transcribed quote from a podcast episode illustrating the subject mention. |
| `entries[].why.quote_start_seconds` | The playback start offset of the quote within the source episode, expressed in seconds. |
| `entries[].signals.state` | The momentum classification for the entry, such as "rising". |

### Notes

- Valid category slugs can be retrieved from [particle/charts-list](/apis/particle/charts-list).
- Composite charts such as "all", "all-entertainment", and "all-sports" only support the "7d" window.
- Use the sort parameter with "acceleration" to reorder ranked items by their growth rate instead of raw volume.
- The include parameter accepts comma-separated values like "timeseries" and "driven_by" to append daily history or attribution data.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.1 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/charts-chart.json`](../../../catalog/models/particle/charts-chart.json) · Store page: https://www.sandbase.ai/model/particle/charts-chart
