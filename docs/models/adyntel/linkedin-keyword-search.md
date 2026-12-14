# Adyntel Linkedin Keyword Search API: pricing, parameters and code examples

`adyntel/linkedin-keyword-search` · data API · Adyntel · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.112 per call · **Modes:** sync

Search the LinkedIn ad library by keyword and read one page.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.112)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "adyntel/linkedin-keyword-search", "keyword": "running shoes"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('adyntel/linkedin-keyword-search', {'keyword': 'running shoes'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("adyntel/linkedin-keyword-search", {
  "keyword": "running shoes"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "adyntel/linkedin-keyword-search", sandbase.Params{
	"keyword": "running shoes",
})
```

Same call via the path form: `POST /v1/api/adyntel/linkedin-keyword-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `country` | string |  | One ISO country code.  |
| `keyword` | string | yes | Keyword to search in the LinkedIn ad library.  |
| `dateOption` | string |  | Date window: current-month, current-year, last-30-days, last-year. A custom range is not on this call.  |
| `continuation_token` | string |  | Token from the previous page.  |

## Details

This API searches the LinkedIn ad library for active and past advertisements matching a specific search query. It returns a paginated list of ad creatives, advertiser metadata, and campaign text. Requests require a search keyword and support optional filters for target country and predefined date windows.

### Use cases

- Monitor competitor advertising messages and creative assets across LinkedIn.
- Track industry keyword trends to identify which brands are running sponsored campaigns.
- Analyze visual creative formats and copy strategies used in specific geographic markets.
- Audit historical sponsored posts and articles matching specific product or service terms.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/adyntel/linkedin-keyword-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "running shoes"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Keyword to search in the LinkedIn ad library. |
| `country` | string | No | One ISO country code. |
| `dateOption` | string | No | Date window: current-month, current-year, last-30-days, last-year. A custom range is not on this call. |
| `continuation_token` | string | No | Token from the previous page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ads": [
    {
      "ad_id": "1718130936",
      "advertiser": {
        "logo_url": "https://media.licdn.com/dms/image/v2/D5603AQGU1eX3zSheWQ/profile-displayphoto-shrink_100_100/profile-displayphoto-shrink_100_100/0/1721056369884?e=1798675200...",
        "name": "Dain Ehring",
        "promoted": true
      },
      "carousel": null,
      "commentary": {
        "link": "https://www.linkedin.com/in/vic-pepe",
        "text": "During an appearance on the Ten Thousand Miles podcast, host Vic Pepe asked, “Is artificial intelligence truly intellige…"
      },
      "creative_type": "SPONSORED_UPDATE_LINKEDIN_ARTICLE",
      "cta": null,
      "destinationUrl": null,
      "eu_transparency": {
        "adDuration": null,
        "endDate": null,
        "impressionsByCountry": [],
        "startDate": null,
        "targeting": {},
        "totalImpressions": null
      },
      "headline": {
        "description": "Spy satellites, Steve Jobs, cloud-based financial ecosystems, and auditable AI | Chronicled in Valley of Death | Founder and investor building software insti...",
        "title": null
      },
      "image": {
        "alt_text": "“Is AI Intelligent?” Is the Wrong Question",
        "url": "https://media.licdn.com/dms/image/v2/D5612AQGj-lKqdShMXQ/article-cover_image-shrink_720_1280/B56aI_IlTfHMAU-/0/1796355548760?e=2147483647&v=beta&t=pGl9i_Sm67..."
      },
      "raw": null,
      "type": "image",
      "view_details_link": "https://www.linkedin.com/ad-library/detail/1718130936"
    }
  ],
  "continuation_token": "1661040403-1796898981599",
  "has_more": true,
  "total_ads": 3304
}
```

### Response fields

| Field | Meaning |
|---|---|
| `ads[].ad_id` | Unique string identifier assigned to the advertisement in the LinkedIn ad library. |
| `ads[].advertiser.name` | Display name of the individual or organization running the advertisement. |
| `ads[].advertiser.logo_url` | URL pointing to the advertiser's profile or company logo image. |
| `ads[].commentary.text` | Main text copy or caption displayed with the sponsored update. |
| `ads[].creative_type` | Format categorization of the ad, such as SPONSORED_UPDATE_LINKEDIN_ARTICLE or SPONSORED_STATUS_UPDATE. |
| `ads[].image.url` | Direct URL hosting the primary image creative used in the ad. |
| `ads[].view_details_link` | Public URL pointing to the detailed listing in the LinkedIn ad library. |
| `continuation_token` | Opaque pagination string required to fetch the subsequent page of search results. |
| `has_more` | Boolean flag indicating whether additional pages of results are available. |
| `total_ads` | Total count of matching advertisements found across all pages for the query. |

### Notes

- Pagination is cursor-based; pass the returned continuation_token into subsequent requests until has_more evaluates to false.
- The dateOption parameter only accepts predefined strings: current-month, current-year, last-30-days, or last-year.
- The country parameter requires a single ISO country code.
- To search ads belonging to a specific organization rather than keywords, use [adyntel/linkedin-company-ads](/apis/adyntel/linkedin-company-ads).
- Data comes from Adyntel and is returned as the source publishes it.

### Pricing

$0.112 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/adyntel/linkedin-keyword-search.json`](../../../catalog/models/adyntel/linkedin-keyword-search.json) · Store page: https://www.sandbase.ai/model/adyntel/linkedin-keyword-search
