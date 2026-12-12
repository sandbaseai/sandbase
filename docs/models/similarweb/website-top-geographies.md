# Similarweb Website Top Geographies API: pricing, parameters and code examples

`similarweb/website-top-geographies` · data API · Similarweb · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.225 per call · **Modes:** sync

Get the countries a website's traffic comes from, with share and visits for each country.

## Pricing

- Depends on parameters (`params.limit`).

Formula: `0.225 * Math.max(1.0, Math.min(10.0, (output.data?.data != nil ? len(output.data.data) : (params.limit ?? 10)) * 1.0))`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "similarweb/website-top-geographies", "domain": "cnn.com", "start_date": "2026-11", "end_date": "2026-11", "metrics": "visits,share"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('similarweb/website-top-geographies', {'domain': 'cnn.com', 'start_date': '2026-11', 'end_date': '2026-11', 'metrics': 'visits,share'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("similarweb/website-top-geographies", {
  "domain": "cnn.com",
  "start_date": "2026-11",
  "end_date": "2026-11",
  "metrics": "visits,share"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "similarweb/website-top-geographies", sandbase.Params{
	"domain": "cnn.com",
	"start_date": "2026-11",
	"end_date": "2026-11",
	"metrics": "visits,share",
})
```

Same call via the path form: `POST /v1/api/similarweb/website-top-geographies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `asc` | boolean |  | Ascending sort when true.  |
| `sort` | string |  | Response field to sort by.  |
| `limit` | integer |  | Maximum countries to return (up to 100).  |
| `domain` | string | yes | Bare website domain without www. or a URL path.  |
| `offset` | integer |  | Page number, starting at 1.  |
| `metrics` | string | yes | Comma-separated metrics: visits, rank, share.  |
| `end_date` | string | yes | Same month as start_date, as YYYY-MM.  |
| `start_date` | string | yes | Month to query, as YYYY-MM. One complete month; data for a month is published by the 10th of the following month.  |
| `web_source` | string |  | Device scope. one of: `desktop`, `mobile_web`, `total`; default `"total"` |
| `granularity` | string |  | Monthly observations. one of: `monthly`; default `"monthly"` |
| `main_domain_only` | boolean |  | Exclude subdomains when true. default `true` |

## Details

Returns the countries that send traffic to a website for one month, with each country's share of traffic and visit count. You send a bare `domain` such as `cnn.com`, the month as `start_date` and `end_date` in `YYYY-MM` format, and the `metrics` you want.

### Use cases

- Check which countries make up most of a news site's audience.
- Compare the US share of visits for two competing websites.
- Find smaller markets where a site already gets traffic.
- Feed country-level visit counts into a market sizing report.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/similarweb/website-top-geographies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"domain": "cnn.com", "start_date": "2026-11", "end_date": "2026-11", "metrics": "visits,share", "limit": 3}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `domain` | string | Yes | Bare website domain without `www.` or a URL path. |
| `start_date` | string | Yes | Month to query, as `YYYY-MM`. |
| `end_date` | string | Yes | Same month as `start_date`, as `YYYY-MM`. |
| `metrics` | string | Yes | Comma-separated metrics: `visits`, `rank`, `share`. |
| `web_source` | string | No | `desktop`, `mobile_web` or `total`. Defaults to `total`. |
| `main_domain_only` | boolean | No | Exclude subdomains when `true`. Defaults to `true`. |
| `granularity` | string | No | Only `monthly`. |
| `limit` | integer | No | Maximum countries to return, up to 100. |
| `offset` | integer | No | Page number, starting at 1. |
| `sort` | string | No | Response field to sort by. |
| `asc` | boolean | No | Ascending sort when `true`. |

### Example response

Real response for the request above, trimmed: lists keep their first item.

```json
{
  "data": [
    {
      "average_visit_duration": null,
      "bounce_rate": null,
      "country": "us",
      "country_name": "United States",
      "country_numeric": 840,
      "pages_per_visit": null,
      "rank": null,
      "share": 0.8353308600062509,
      "visits": 204560457.7072931
    }
  ],
  "meta": {
    "last_updated": "2026-11-30",
    "query": {
      "asc": null,
      "limit": 3,
      "offset": 0,
      "sort": null
    },
    "request": {
      "domain": "cnn.com",
      "end_date": "2026-11-30",
      "format": "json",
      "granularity": "monthly",
      "main_domain_only": true,
      "metrics": [
        "visits",
        "share"
      ],
      "start_date": "2026-11-01",
      "web_source": "total"
    },
    "status": "success"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[]` | One item per country, ordered by traffic. |
| `data[].country` | Lowercase two-letter country code, for example `us`. |
| `data[].country_name` | English name of the country. |
| `data[].share` | Fraction of the site's traffic from this country. `0.84` means about 84 percent. |
| `data[].visits` | Visits from this country in the month. The value is a decimal, so round it for display. |
| `data[].rank` | Country rank. It is `null` unless you request `rank` in `metrics`. |
| `meta.request` | The parameters the call applied, with the month expanded to full dates. |
| `meta.last_updated` | Date of the most recent data update, as `YYYY-MM-DD`. |

### Notes

- Query one month at a time: `start_date` and `end_date` must be the same month. Data for a month is published by the 10th of the following month.
- Pass the domain only. Leave out `www.`, the scheme and any path.
- Metrics you do not request come back as `null`.

### Pricing

$0.225 per country returned, up to 10 countries ($2.25) per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/similarweb/website-top-geographies.json`](../../../catalog/models/similarweb/website-top-geographies.json) · Store page: https://www.sandbase.ai/model/similarweb/website-top-geographies
