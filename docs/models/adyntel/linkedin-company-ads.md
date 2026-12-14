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

Ads in ads. The page also has page_id, total_ads, continuation_token, and is_last_page. extract=number_of_ads can return a count without an ad list.

### When to use

Read one page of LinkedIn ads for a company domain or a LinkedIn page id. 5 credits when ads is not empty, or when extract is number_of_ads. An empty ad list and HTTP 204 cost nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/adyntel/linkedin-company-ads" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ads": [
    {
      "ad_id": "<ad_id>",
      "type": "<type>",
      "creative_type": "<creative_type>",
      "advertiser": {},
      "commentary": {},
      "view_details_link": "<view_details_link>"
    }
  ]
}
```

### Notes

- Data comes from Adyntel and is returned as the source publishes it.

### Pricing

$0.112 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/adyntel/linkedin-company-ads.json`](../../../catalog/models/adyntel/linkedin-company-ads.json) · Store page: https://www.sandbase.ai/model/adyntel/linkedin-company-ads
