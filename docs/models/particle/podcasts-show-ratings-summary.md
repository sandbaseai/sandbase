# Particle Podcasts Show Ratings Summary API: pricing, parameters and code examples

`particle/podcasts-show-ratings-summary` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use for a show's average rating and count per storefront, plus the combined figure and what recent reviews say in aggregate.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-show-ratings-summary", "id": "the-daily"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-show-ratings-summary', {'id': 'the-daily'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-show-ratings-summary", {
  "id": "the-daily"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-show-ratings-summary", sandbase.Params{
	"id": "the-daily",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-show-ratings-summary` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |

## Details

The Particle Podcasts Show Ratings Summary API returns overall and localized review statistics for a specified podcast, along with an AI-generated sentiment summary of recent listener feedback. It requires a show identifier passed as an established slug, a Particle ID, or an Apple collection ID.

### Use cases

- Display aggregate star ratings and review counts across multiple international storefronts on a podcast directory page.
- Monitor changes in star distribution histograms across individual platforms and regional storefronts.
- Analyze high-level audience reception using the narrative sentiment summary of recent listener reviews.
- Benchmark a show's cumulative global performance by comparing combined rating averages across different podcasts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-show-ratings-summary" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "the-daily"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "combined": {
    "computed_at": "2026-12-14T11:50:34.998081Z",
    "histogram": {
      "stars_1": 619,
      "stars_2": 155,
      "stars_3": 200,
      "stars_4": 139,
      "stars_5": 847
    },
    "platform_slug": "",
    "rating_average": 3.225913265306122,
    "rating_count": 1960
  },
  "entries": [
    {
      "computed_at": "2026-11-28T12:29:57.156266Z",
      "histogram": {
        "stars_1": 32,
        "stars_2": 17,
        "stars_3": 11,
        "stars_4": 12,
        "stars_5": 173
      },
      "locale": "au",
      "platform_slug": "apple",
      "rating_average": 4.13,
      "rating_count": 245
    }
  ],
  "podcast_id": "1T88vwYCcGD71j6IkLI3SQ",
  "sentiment": {
    "generated_at": "2026-12-14T11:50:40.39403Z",
    "platform_slug": "apple",
    "rating_count_in_window": 100,
    "summary_text": "The Daily's recent ratings remain sharply polarized, with a loyal daily-listening base praising its depth and reporting even on topics they didn't expect to ...",
    "window_end": "2026-12-13T02:34:42Z",
    "window_start": "2026-11-04T03:58:56Z"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `podcast_id` | Unique Particle identifier for the requested podcast show. |
| `combined.rating_average` | Cumulative average star rating across all indexed platforms and regions, represented as a float. |
| `combined.rating_count` | Total number of ratings aggregated across all supported platforms and locales. |
| `combined.histogram` | Object mapping individual star values (stars_1 through stars_5) to their cumulative rating counts. |
| `entries[].locale` | Two-letter country code indicating the regional storefront for the platform entry, such as 'au' or 'ca'. |
| `entries[].platform_slug` | Identifier for the platform where the ratings originate, such as 'apple'. |
| `entries[].rating_average` | Average star rating recorded for that specific platform and locale combination. |
| `entries[].computed_at` | ISO 8601 UTC timestamp indicating when the platform ratings breakdown was calculated. |
| `sentiment.summary_text` | Narrative textual overview summarizing listener feedback from recent reviews within the sample window. |
| `sentiment.rating_count_in_window` | Number of listener reviews analyzed to produce the sentiment summary between window_start and window_end. |

### Notes

- Input slugs must be retrieved from responses of discovery endpoints such as [particle/podcasts-search](/apis/particle/podcasts-search) or [particle/podcasts-lookup](/apis/particle/podcasts-lookup); manually constructing slugs will return a 404 error.
- The endpoint accepts a string `id` parameter representing a valid slug, Particle ID, or Apple numeric collection ID.
- The `sentiment` object is conditionally generated and will only appear when recent reviews are available within the specified analysis window.
- For raw rating entries without sentiment summaries, see [particle/podcasts-show-ratings](/apis/particle/podcasts-show-ratings).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-show-ratings-summary.json`](../../../catalog/models/particle/podcasts-show-ratings-summary.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-show-ratings-summary
