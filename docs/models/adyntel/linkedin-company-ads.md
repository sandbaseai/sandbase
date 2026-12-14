# Adyntel Linkedin Company Ads API: pricing, parameters and code examples

`adyntel/linkedin-company-ads` · data API · Adyntel · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.112 per call · **Modes:** sync

Read one page of LinkedIn ads for a company domain or a LinkedIn page id.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.112)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "adyntel/linkedin-company-ads"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('adyntel/linkedin-company-ads', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("adyntel/linkedin-company-ads", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "adyntel/linkedin-company-ads", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/adyntel/linkedin-company-ads` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `extract` | string |  | Set to number_of_ads to return the count instead of the ad page.  |
| `live_ads` | boolean |  | When true, only ads that are live. Omit it for the default, which is false.  |
| `company_domain` | string |  | Company hostname, such as hubspot.com. return this or linkedin_page_id.  |
| `linkedin_page_id` | string |  | LinkedIn page id. Sent as a string. return this or company_domain.  |
| `continuation_token` | string |  | Token from the previous page.  |

## Details

This API retrieves active and historical LinkedIn ad creatives for a specific organization using either its domain name or its LinkedIn page ID. Responses include a list of ad creatives with headlines, commentary text, media links, and EU transparency details alongside pagination metadata. Setting the extract parameter allows you to return the total ad count without downloading individual ad objects.

### Use cases

- Track competitor creative messaging, format types, and positioning shifts across LinkedIn.
- Audit active and past paid campaigns for a specific brand or domain.
- Extract copy and creative assets from sponsored status updates and video ads for ad intelligence.
- Check total ad volume for prospective or current client domains before pulling full ad creative records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/adyntel/linkedin-company-ads" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_domain": "hubspot.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_domain` | string | No | Company hostname, such as hubspot.com. return this or linkedin_page_id. |
| `linkedin_page_id` | string | No | LinkedIn page id. Sent as a string. return this or company_domain. |
| `continuation_token` | string | No | Token from the previous page. |
| `extract` | string | No | Set to number_of_ads to return the count instead of the ad page. |
| `live_ads` | boolean | No | When true, only ads that are live. Omit it for the default, which is false. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ads": [
    {
      "ad_id": "1667471314",
      "advertiser": {
        "logo_url": "https://media.licdn.com/dms/image/v2/C4D0BAQF8H-SLmMDZlA/company-logo_100_100/company-logo_100_100/0/1646683330132/hubspot_logo?e=1798675200&v=beta&t=RbzjzCO...",
        "name": "HubSpot",
        "promoted": true
      },
      "carousel": null,
      "commentary": {
        "link": null,
        "text": "Take back your keyboard. HubSpot notetaker logs conversations in your CRM and keeps next steps clear, so deals keep movi…"
      },
      "creative_type": "SPONSORED_VIDEO",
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
        "description": "Promoted",
        "title": "Notes that write themselves."
      },
      "image": {
        "alt_text": null,
        "url": "https://media.licdn.com/dms/image/v2/D4E10AQEFQ6diHoyk3A/videocover-high/B4EaJcYi3LJQBI-/0/1796846270115?e=2147483647&v=beta&t=5GWrYohj0gYF6QxRS9eLEd1cX557RW..."
      },
      "raw": null,
      "type": "video",
      "view_details_link": "https://www.linkedin.com/ad-library/detail/1667471314"
    }
  ],
  "continuation_token": "1663952224-1796680370167",
  "countries": null,
  "is_last_page": false,
  "keyword": null,
  "page_id": "68529",
  "total_ads": 1724
}
```

### Response fields

| Field | Meaning |
|---|---|
| `ads[].ad_id` | Unique numeric identifier for the specific ad creative as a string. |
| `ads[].advertiser.name` | The registered company or organization name running the ad. |
| `ads[].creative_type` | The format classification of the ad, such as SPONSORED_VIDEO or SPONSORED_STATUS_UPDATE. |
| `ads[].commentary.text` | The primary post body text accompanying the ad creative. |
| `ads[].headline.title` | The headline title text displayed on the ad unit. |
| `ads[].image.url` | The direct URL to the image asset or video poster thumbnail. |
| `ads[].view_details_link` | Direct URL to view the ad entry in LinkedIn's public Ad Library. |
| `continuation_token` | Pagination token to provide in subsequent requests to retrieve the next page of ads. |
| `is_last_page` | Boolean flag indicating whether there are additional pages of ads left to paginate. |
| `total_ads` | Total count of ads identified for the given company or page ID. |

### Notes

- Either `company_domain` (e.g., `hubspot.com`) or `linkedin_page_id` is required in the request payload.
- Pass `continuation_token` from a response into subsequent requests to paginate through ads until `is_last_page` returns true.
- Set `extract` to `number_of_ads` to retrieve only the ad count rather than the list of ad records.
- To search LinkedIn ads by content query rather than company identifier, consider using [adyntel/linkedin-keyword-search](/apis/adyntel/linkedin-keyword-search).
- Data comes from Adyntel and is returned as the source publishes it.

### Pricing

$0.112 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/adyntel/linkedin-company-ads.json`](../../../catalog/models/adyntel/linkedin-company-ads.json) · Store page: https://www.sandbase.ai/model/adyntel/linkedin-company-ads
