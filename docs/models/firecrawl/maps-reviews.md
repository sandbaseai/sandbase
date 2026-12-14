# Firecrawl Maps Reviews API: pricing, parameters and code examples

`firecrawl/maps-reviews` · data API · Firecrawl · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.02 per call · **Modes:** sync

Public reviews (e.g.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.02)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "firecrawl/maps-reviews", "feature_id": "0x808580f112dc711d:0xbfb3fcde3487fb40"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('firecrawl/maps-reviews', {'feature_id': '0x808580f112dc711d:0xbfb3fcde3487fb40'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("firecrawl/maps-reviews", {
  "feature_id": "0x808580f112dc711d:0xbfb3fcde3487fb40"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "firecrawl/maps-reviews", sandbase.Params{
	"feature_id": "0x808580f112dc711d:0xbfb3fcde3487fb40",
})
```

Same call via the path form: `POST /v1/api/firecrawl/maps-reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Review order: relevance, newest, highest or lowest (case-insensitive aliases such as most_relevant, most_recent, highest_rating and lowest_rating are accepted). No oldest-first order is available: read the oldest…  |
| `count` | number |  | Reviews to return in this request (page size); the endpoint caps a page at 60. Use cursor for further pages.  |
| `limit` | number |  | Alias for count: reviews to return in this request (1 to 60). Omit when count is set.  |
| `cursor` | string |  | The next_cursor from a previous reviews call with the same feature_id and sort. Omit for the first page. Pattern: ^[1-4]\.[A-Za-z0-9_=-]{1,512}$.  |
| `language` | string |  | Language translates review text into (hl), e.g. en, es, ru, pt-BR. Default en. Pattern: ^[a-z]{2,3}(-[A-Za-z]{2,4})?$.  |
| `feature_id` | string | yes | Maps feature id, e.g. 0x808580f112dc711d:0xbfb3fcde3487fb40 (the !1s… segment of a Maps place URL). Pattern: ^0x[0-9a-fA-F]{1,16}:0x[0-9a-fA-F]{1,16}$.  |

## Details

This API retrieves public user reviews and owner responses for a specific business on Maps using its feature ID. It returns a paginated list of reviews with star ratings, published timestamps, review text, and image links, alongside a statistical summary of the returned batch. You can configure page size, review translation language, and sort order.

### Use cases

- Monitor newly published customer feedback and ratings for a restaurant or storefront in real time.
- Track business responsiveness by measuring owner response rates and reply timestamps.
- Perform sentiment analysis on translated customer review text across international locations.
- Display recent user reviews and photo attachments directly on local business landing pages.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/firecrawl/maps-reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"feature_id": "0x808580f112dc711d:0xbfb3fcde3487fb40"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `count` | number | No | Reviews to return in this request (page size); the endpoint caps a page at 60. Use cursor for further pages. |
| `cursor` | string | No | The next_cursor from a previous reviews call with the same feature_id and sort. Omit for the first page. Pattern: ^[1-4]\.[A-Za-z0-9_=-]{1,512}$. |
| `feature_id` | string | Yes | Maps feature id, e.g. 0x808580f112dc711d:0xbfb3fcde3487fb40 (the !1s… segment of a Maps place URL). Pattern: ^0x[0-9a-fA-F]{1,16}:0x[0-9a-fA-F]{1,16}$. |
| `language` | string | No | Language translates review text into (hl), e.g. en, es, ru, pt-BR. Default en. Pattern: ^[a-z]{2,3}(-[A-Za-z]{2,4})?$. |
| `limit` | number | No | Alias for count: reviews to return in this request (1 to 60). Omit when count is set. |
| `sort` | string | No | Review order: relevance, newest, highest or lowest (case-insensitive aliases such as most_relevant, most_recent, highest_rating and lowest_rating are accepted). No oldest-first order is available: read the oldest reviews by paging newest until has_more is false. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 10,
  "feature_id": "0x808580f112dc711d:0xbfb3fcde3487fb40",
  "has_more": true,
  "next_cursor": "2.Ci8IARInCgoAP72F2ccwRX__EhA38wAlMgJBDtD1QVUAAAAAGgf_Al2ccwRXGAAiAA",
  "observed_at_ms": 1797128945123,
  "reviews": [
    {
      "author_name": "Ed L.",
      "author_photo": "https://maps.firecrawl.dev/photo/aHR0cHM6Ly9saDMuZ29vZ2xldXNlcmNvbnRlbnQuY29tL2EtL0FMVi1ValVLOWJiZy1TSldwUmN1SFg4dzc1cGZ1QnE0QUF2TjJMUndTM0xCMUpFZ2tEMm1TLTUz...",
      "author_url": null,
      "images": [],
      "language": "en",
      "original_text": null,
      "owner_response": null,
      "published_at_ms": 1797116416316,
      "rating": 3,
      "relative_time": "3 hours ago",
      "review_id": "Ci9DQUlRQUNvZENodHljRjlvT2tSTVNXTkhTMmgwVVV4T1JrUlhZME5SZEZCWlVVRRAB",
      "review_url": "https://maps.firecrawl.dev/place/0x808580f112dc711d%3A0xbfb3fcde3487fb40#review-Ci9DQUlRQUNvZENodHljRjlvT2tSTVNXTkhTMmgwVVV4T1JrUlhZME5SZEZCWlVVRRAB",
      "text": "Good pizza but extremely slow service. Just ordered a couple of slices from the ready made rack and still ended up waiting over half an hour. They could have..."
    }
  ],
  "sort": "newest",
  "source_url": "https://maps.firecrawl.dev/place/0x808580f112dc711d%3A0xbfb3fcde3487fb40",
  "summary": {
    "owner_response_rate": 0.8,
    "owner_responses": 8,
    "sample_average_rating": 3.9,
    "sample_histogram": {
      "1": 1,
      "2": 0,
      "3": 3,
      "4": 1,
      "5": 5
    },
    "sample_size": 10,
    "with_text": 8
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of reviews returned in the current response page. |
| `has_more` | A boolean indicating whether additional review pages are available to fetch. |
| `next_cursor` | The pagination token to supply in subsequent requests to retrieve the next set of reviews. |
| `reviews[].author_name` | The display name of the user who submitted the review. |
| `reviews[].published_at_ms` | The Unix epoch timestamp in milliseconds when the review was posted. |
| `reviews[].rating` | The numerical star rating given by the reviewer, on a scale from 1 to 5. |
| `reviews[].text` | The written content of the review, or null if the review was submitted with only a star rating. |
| `reviews[].owner_response.text` | The text of the business owner's reply to the review, or null if no reply was made. |
| `summary.owner_response_rate` | The ratio of reviews with business owner replies within the returned sample, expressed from 0.0 to 1.0. |
| `summary.sample_histogram` | A breakdown of review counts per star rating (keys '1' through '5') within the returned sample. |

### Notes

- Pagination uses `next_cursor` passed into the `cursor` parameter; keep the identical `feature_id` and `sort` values until `has_more` evaluates to false.
- Review limits per page (`count` or alias `limit`) accept values up to 60.
- Sorting options include `relevance`, `newest`, `highest`, and `lowest`; to read the oldest reviews, page through the `newest` sort to the end.
- Data comes from Firecrawl Maps and is returned as the source publishes it.

### Pricing

$0.02 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/firecrawl/maps-reviews.json`](../../../catalog/models/firecrawl/maps-reviews.json) · Store page: https://www.sandbase.ai/model/firecrawl/maps-reviews
