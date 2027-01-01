# FRED API: 35 endpoints with pricing and code examples

Call 35 FRED endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search FRED in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22FRED%22) · Add keywords or filter by type and price. No API key required.

[View 3 endpoints with a shared daily allowance](../browse/free-quota.md#quota-fred) · [Check remaining calls](https://sandbaseai.github.io/cli/api-quota/)

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fred/category`](../models/fred/category.md) | category from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Fcategory#inspect) |
| [`fred/category-children`](../models/fred/category-children.md) | Get Category Children from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Fcategory-children#inspect) |
| [`fred/category-related`](../models/fred/category-related.md) | Get Category Related from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Fcategory-related#inspect) |
| [`fred/category-related-tags`](../models/fred/category-related-tags.md) | Get Category Related Tags from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Fcategory-related-tags#inspect) |
| [`fred/category-series`](../models/fred/category-series.md) | Get Category Series from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Fcategory-series#inspect) |
| [`fred/category-tags`](../models/fred/category-tags.md) | Get Category Tags from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Fcategory-tags#inspect) |
| [`fred/geo-regional-data`](../models/fred/geo-regional-data.md) | GeoFRED Regional Data from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Fgeo-regional-data#inspect) |
| [`fred/geo-series-data`](../models/fred/geo-series-data.md) | GeoFRED Series Data from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Fgeo-series-data#inspect) |
| [`fred/geo-series-group`](../models/fred/geo-series-group.md) | GeoFRED Series Group from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Fgeo-series-group#inspect) |
| [`fred/geo-shapes-file`](../models/fred/geo-shapes-file.md) | GeoFRED Shape Files from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Fgeo-shapes-file#inspect) |
| [`fred/related-tags`](../models/fred/related-tags.md) | Get Related Tags from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Frelated-tags#inspect) |
| [`fred/release`](../models/fred/release.md) | Get Release from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Frelease#inspect) |
| [`fred/release-dates`](../models/fred/release-dates.md) | Get Release Dates from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Frelease-dates#inspect) |
| [`fred/release-related-tags`](../models/fred/release-related-tags.md) | Get Release Related Tags from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Frelease-related-tags#inspect) |
| [`fred/release-series`](../models/fred/release-series.md) | Get Release Series from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Frelease-series#inspect) |
| [`fred/release-sources`](../models/fred/release-sources.md) | Get Release Sources from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Frelease-sources#inspect) |
| [`fred/release-tables`](../models/fred/release-tables.md) | Get Release Tables from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Frelease-tables#inspect) |
| [`fred/release-tags`](../models/fred/release-tags.md) | Get Release Tags from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Frelease-tags#inspect) |
| [`fred/releases`](../models/fred/releases.md) | Get Releases from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Freleases#inspect) |
| [`fred/releases-dates`](../models/fred/releases-dates.md) | Get Releases Dates from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Freleases-dates#inspect) |
| [`fred/series`](../models/fred/series.md) | Get Series from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Fseries#inspect) · [Free quota](https://sandbaseai.github.io/cli/api-quota/?model=fred%2Fseries) |
| [`fred/series-categories`](../models/fred/series-categories.md) | Get Series Categories from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Fseries-categories#inspect) |
| [`fred/series-observations`](../models/fred/series-observations.md) | Get Series Observations from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Fseries-observations#inspect) · [Free quota](https://sandbaseai.github.io/cli/api-quota/?model=fred%2Fseries-observations) |
| [`fred/series-release`](../models/fred/series-release.md) | Get Series Release from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Fseries-release#inspect) |
| [`fred/series-search`](../models/fred/series-search.md) | Search Series from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Fseries-search#inspect) · [Free quota](https://sandbaseai.github.io/cli/api-quota/?model=fred%2Fseries-search) |
| [`fred/series-search-related-tags`](../models/fred/series-search-related-tags.md) | Search Series Related Tags from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Fseries-search-related-tags#inspect) |
| [`fred/series-search-tags`](../models/fred/series-search-tags.md) | Search Series Tags from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Fseries-search-tags#inspect) |
| [`fred/series-tags`](../models/fred/series-tags.md) | Get Series Tags from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Fseries-tags#inspect) |
| [`fred/series-updates`](../models/fred/series-updates.md) | Get Series Updates from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Fseries-updates#inspect) |
| [`fred/series-vintagedates`](../models/fred/series-vintagedates.md) | Get Series Vintage Dates from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Fseries-vintagedates#inspect) |
| [`fred/source`](../models/fred/source.md) | Get Source from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Fsource#inspect) |
| [`fred/source-releases`](../models/fred/source-releases.md) | Get Source Releases from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Fsource-releases#inspect) |
| [`fred/sources`](../models/fred/sources.md) | Get Sources from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Fsources#inspect) |
| [`fred/tags`](../models/fred/tags.md) | Get Tags from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Ftags#inspect) |
| [`fred/tags-series`](../models/fred/tags-series.md) | Get Tags Series from FRED. Returns the official FRED API response unchanged. | [$1e-05 per call](https://sandbaseai.github.io/cli/?model=fred%2Ftags-series#inspect) |

## Quick start

[Preview `fred/category` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fred%2Fcategory) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fred/category", "file_type": "json"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
