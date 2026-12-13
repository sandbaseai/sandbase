# Firecrawl Maps Maps Search API: pricing, parameters and code examples

`firecrawl/maps-search` · data API · Firecrawl · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.02 per call · **Modes:** sync

Find businesses such as restaurants, cafes, hotels and shops on Maps by free-text query (name and/or 'category in city').

## Pricing

- **$0.02 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "firecrawl/maps-search", "query": "Tony'\''s Pizza Napoletana San Francisco"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('firecrawl/maps-search', {'query': "Tony's Pizza Napoletana San Francisco"})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("firecrawl/maps-search", {
  "query": "Tony's Pizza Napoletana San Francisco"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "firecrawl/maps-search", sandbase.Params{
	"query": "Tony's Pizza Napoletana San Francisco",
})
```

Same call via the path form: `POST /v1/api/firecrawl/maps-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order of the places within each returned page. relevance (default) keeps 's order, with places whose name matches the query moved first. review_count and rating sort the page highest first, places with an unknown value…  |
| `limit` | number |  | Optional maximum number of places to return from this page (1 to 20). Defaults to all places on the page (up to 20), applied after area filtering and in-page sorting; pagination still advances by 20-place pages.  |
| `query` | string | yes | Business name and/or category with a location, e.g. 'Tony's Pizza Napoletana San Francisco' or 'dentist Austin TX'.  |
| `cursor` | string |  | The next_cursor from a previous search with the same query, latitude and longitude. Omit for the first page. Pattern: ^[0-9]{1,4}$.  |
| `country` | string |  | Two-letter country code (gl), e.g. ca, ro, sa. Ranks and localizes results for that country and drops places located elsewhere. Omit for results ranked for the US with no country filter. Pattern: ^[A-Za-z]{2}$.  |
| `category` | array |  | Optional place category, or a list of them, as names them in language (e.g. Indian restaurant, gold dealer). Keeps places with a category containing one of the phrases as whole words, ignoring case and accents; places…  |
| `language` | string |  | Language of place names, addresses and labels (hl), e.g. en, ro, ru, pt-BR. Default en. Pattern: ^[a-z]{2,3}(-[A-Za-z]{2,4})?$.  |
| `latitude` | number |  | Optional search centre; provide with longitude. ranks results around it. With radius_km it is also the centre of a hard distance filter. Defaults to the contiguous US centroid; the query text carries the location.  |
| `locality` | string |  | Optional city, district, neighbourhood, region or postal code the places must be in, written as writes addresses in language (e.g. Brooklyn, Al Olaya, 12683). Places whose address does not name it, as whole words…  |
| `longitude` | number |  | Longitude.  |
| `radius_km` | number |  | Optional radius in kilometres around latitude/longitude (both required with it). The map viewport sent to is sized to the circle, so ranks places inside it. Places whose coordinates are farther than this great-circle…  |
| `min_reviews` | number |  | Only with sort rating: places with fewer reviews than this (or an unknown count) are ranked after every place that has at least this many, so a 5.0 from three reviews does not outrank a 4.8 from 2,000. Places are…  |
| `include_opening_hours` | boolean |  | Set false to return opening_hours as null for every place, which shrinks the response by the seven-day schedule. Default true.  |

## Details

Find businesses such as restaurants, cafes, hotels and shops on Maps by free-text query (name and/or 'category in city'). Returns up to 20 places per page (default 20; optional limit caps returned places from 1 to 20 after area filtering and in-page sorting, while pagination still advances in 20-place pages) with feature_id (input for reviews/rating_trend), place_id, categories, address, coordinates, aggregate rating, review count, phone, website, operating status (business_status: operational, temporarily_closed or permanently_closed) and the coming week's opening hours. Pass next_cursor as cursor to fetch the next 20 places until has_more is false; a page can repeat a place that appeared on an earlier page, so de-duplicate by feature_id. language sets 's hl (default en). country sets 's gl (default us) and, when passed, is a hard filter: places located in another country are dropped. locality is an optional hard filter on the address (city, district, neighbourhood, region or postal code). latitude and longitude centre the search viewport; with radius_km, places farther than that great-circle distance from the point are also dropped. category keeps places whose categories name a given phrase (see dropped_by_category). dropped_outside_area counts the places these filters removed from the page, so a page can hold fewer than 20 places while has_more is true; keep paging with next_cursor. include_opening_hours false returns opening_hours as null to keep responses small. When 's first page has no place in the requested area the call fails with not_found (issue outside_requested_area) instead of returning places from elsewhere; places dropped from a page are listed in a results_outside_requested_area warning. Places whose name matches a venue the query names move to the top of the page (name_match). sort (review_count or rating) and min_reviews reorder each returned page, not results across pages.

### When to use

Find businesses such as restaurants, cafes, hotels and shops on Maps by free-text query (name and/or 'category in city'). Returns up to 20 places per page (default 20; optional limit caps returned places from 1 to 20 after area filtering and in-page sorting, while pagination still advances in 20-place pages) with feature_id (input for reviews/rating_trend), place_id, categories, address, coordinates, aggregate rating, review count, phone, website, operating status (business_status: operational, temporarily_closed or permanently_closed) and the coming week's opening hours. Pass next_cursor as cursor to fetch the next 20 places until has_more is false; a page can repeat a place that appeared on an earlier page, so de-duplicate by feature_id. language sets 's hl (default en). country sets 's gl (default us) and, when passed, is a hard filter: places located in another country are dropped. locality is an optional hard filter on the address (city, district, neighbourhood, region or postal code). latitude and longitude centre the search viewport; with radius_km, places farther than that great-circle distance from the point are also dropped. category keeps places whose categories name a given phrase (see dropped_by_category). dropped_outside_area counts the places these filters removed from the page, so a page can hold fewer than 20 places while has_more is true; keep paging with next_cursor. include_opening_hours false returns opening_hours as null to keep responses small. When 's first page has no place in the requested area the call fails with not_found (issue outside_requested_area) instead of returning places from elsewhere; places dropped from a page are listed in a results_outside_requested_area warning. Places whose name matches a venue the query names move to the top of the page (name_match). sort (review_count or rating) and min_reviews reorder each returned page, not results across pages.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/firecrawl/maps-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Tony's Pizza Napoletana San Francisco"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | array<string> | No | Optional place category, or a list of them, as names them in language (e.g. Indian restaurant, gold dealer). Keeps places with a category containing one of the phrases as whole words, ignoring case and accents; places without categories are kept. Dropped places are counted in dropped_by_category. |
| `country` | string | No | Two-letter country code (gl), e.g. ca, ro, sa. Ranks and localizes results for that country and drops places located elsewhere. Omit for results ranked for the US with no country filter. Pattern: ^[A-Za-z]{2}$. |
| `cursor` | string | No | The next_cursor from a previous search with the same query, latitude and longitude. Omit for the first page. Pattern: ^[0-9]{1,4}$. |
| `include_opening_hours` | boolean | No | Set false to return opening_hours as null for every place, which shrinks the response by the seven-day schedule. Default true. |
| `language` | string | No | Language of place names, addresses and labels (hl), e.g. en, ro, ru, pt-BR. Default en. Pattern: ^[a-z]{2,3}(-[A-Za-z]{2,4})?$. |
| `latitude` | number | No | Optional search centre; provide with longitude. ranks results around it. With radius_km it is also the centre of a hard distance filter. Defaults to the contiguous US centroid; the query text carries the location. |
| `limit` | number | No | Optional maximum number of places to return from this page (1 to 20). Defaults to all places on the page (up to 20), applied after area filtering and in-page sorting; pagination still advances by 20-place pages. |
| `locality` | string | No | Optional city, district, neighbourhood, region or postal code the places must be in, written as writes addresses in language (e.g. Brooklyn, Al Olaya, 12683). Places whose address does not name it, as whole words ignoring case and accents, are dropped. When some place's address names it as its city or district, places that name it only through their region (a governorate or province of the same name) are dropped; without country, places outside the country most matched places are in are dropped too. Korean localities also match with an administrative suffix (강남 matches 강남구); Arabic and Persian letter forms and digits are unified. A place whose address is written in another script than the locality (Arabic locality, romanised address) is checked against the same search in the locality's script (Arabic, Korean, Hebrew, Greek or Thai) and dropped when that address names another place; when it still cannot be checked it is kept with in_locality unverified. |
| `longitude` | number | No | Longitude. |
| `min_reviews` | number | No | Only with sort rating: places with fewer reviews than this (or an unknown count) are ranked after every place that has at least this many, so a 5.0 from three reviews does not outrank a 4.8 from 2,000. Places are reordered, not dropped. |
| `query` | string | Yes | Business name and/or category with a location, e.g. 'Tony's Pizza Napoletana San Francisco' or 'dentist Austin TX'. |
| `radius_km` | number | No | Optional radius in kilometres around latitude/longitude (both required with it). The map viewport sent to is sized to the circle, so ranks places inside it. Places whose coordinates are farther than this great-circle distance are dropped and counted in dropped_outside_area; places without coordinates are kept. |
| `sort` | string | No | Order of the places within each returned page. relevance (default) keeps 's order, with places whose name matches the query moved first. review_count and rating sort the page highest first, places with an unknown value last, ties in 's order. 's pagination stays relevance-ordered: the sort applies within each page of 20, not across all results, so page through and merge to rank a whole area. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 1,
  "dropped_outside_area": 0,
  "has_more": false,
  "next_cursor": null,
  "observed_at_ms": 1797128941372,
  "query": "Tony's Pizza Napoletana San Francisco",
  "results": [
    {
      "address": "1570 Stockton St, San Francisco, CA 94133",
      "address_lines": [
        "1570 Stockton St"
      ],
      "business_status": "operational",
      "categories": [
        "Pizza restaurant"
      ],
      "editorial_summary": "Bustling Italian eatery with varied pizza options from coal-fired to Roman-style, plus beer on tap.",
      "feature_id": "0x808580f112dc711d:0xbfb3fcde3487fb40",
      "latitude": 37.8003815,
      "longitude": -122.4090457,
      "maps_url": "https://maps.firecrawl.dev/place/0x808580f112dc711d%3A0xbfb3fcde3487fb40",
      "name": "Tony's Pizza Napoletana",
      "name_match": "exact",
      "opening_hours": [
        {
          "date": "2026-12-12",
          "day": "Saturday",
          "hours": [
            "12–11 PM"
          ]
        }
      ],
      "phone": "(415) 835-9888",
      "phone_e164": "+14158359888",
      "place_id": "ChIJHXHcEvGAhYARQPuHNN78s78",
      "price_level": null,
      "rating": 4.5,
      "review_count": 10961,
      "timezone": "America/Los_Angeles",
      "website": "http://tonyspizzanapoletana.com/"
    }
  ],
  "source_url": "https://maps.firecrawl.dev/search?q=Tony%27s+Pizza+Napoletana+San+Francisco"
}
```

### Notes

- Data comes from Firecrawl Maps through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.02 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/firecrawl/maps-search.json`](../../../catalog/models/firecrawl/maps-search.json) · Store page: https://www.sandbase.ai/model/firecrawl/maps-search
