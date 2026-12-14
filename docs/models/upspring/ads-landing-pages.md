# Upspring Ads Landing Pages API: pricing, parameters and code examples

`upspring/ads-landing-pages` · data API · Upspring · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use to find the landing pages brands return their Meta ads to, by type, market or language.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upspring/ads-landing-pages"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upspring/ads-landing-pages', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("upspring/ads-landing-pages", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "upspring/ads-landing-pages", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/upspring/ads-landing-pages` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Free text up to 100 characters: brand names, domains and URLs, page titles and page types.  |
| `sort` | string |  | rank (strongest first, default), share of the brand's active ads, or recent.  |
| `limit` | number |  | Pages per page, 1 to 50. Default 25.  |
| `active` | string |  | true (default) for pages with a running ad, all to include the rest.  |
| `cursor` | string |  | meta.next_cursor from the previous page, verbatim. return the same filters with it; a cursor replayed with changed filters is refused.  |
| `category` | string |  | One category id within a vertical, from taxonomy/verticals.  |
| `language` | string |  | Comma-separated page languages: de, en, es, fr, it, nl, pt.  |
| `vertical` | string |  | One vertical id.  |
| `countries` | string |  | Comma-separated ISO country codes, for example US or US,GB: only pages with an active ad in those markets or one that runs everywhere. Omit for every market.  |
| `page_type` | string |  | One page type id, for example the_pdp_classic.  |
| `advertiser_id` | string |  | Only this advertiser's pages.  |

## Details

{data: pages, meta: {next_cursor}}.

### When to use

Use to find the landing pages brands return their Meta ads to, by type, market or language.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upspring/ads-landing-pages" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | No | Free text up to 100 characters: brand names, domains and URLs, page titles and page types. |
| `advertiser_id` | string | No | Only this advertiser's pages. |
| `vertical` | string | No | One vertical id. |
| `category` | string | No | One category id within a vertical, from taxonomy/verticals. |
| `page_type` | string | No | One page type id, for example the_pdp_classic. |
| `countries` | string | No | Comma-separated ISO country codes, for example US or US,GB: only pages with an active ad in those markets or one that runs everywhere. Omit for every market. |
| `language` | string | No | Comma-separated page languages: de, en, es, fr, it, nl, pt. |
| `active` | string | No | true (default) for pages with a running ad, all to include the rest. |
| `sort` | string | No | rank (strongest first, default), share of the brand's active ads, or recent. |
| `limit` | number | No | Pages per page, 1 to 50. Default 25. |
| `cursor` | string | No | meta.next_cursor from the previous page, verbatim. return the same filters with it; a cursor replayed with changed filters is refused. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "page_id": "<page_id>",
      "advertiser": {},
      "url": "<url>",
      "title": "<title>",
      "page_type": {},
      "traffic_share": 0,
      "active_ad_count": 0,
      "screenshots": {}
    }
  ]
}
```

### Notes

- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/ads-landing-pages.json`](../../../catalog/models/upspring/ads-landing-pages.json) · Store page: https://www.sandbase.ai/model/upspring/ads-landing-pages
