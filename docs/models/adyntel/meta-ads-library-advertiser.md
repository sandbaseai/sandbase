# Adyntel Meta Ads Library Advertiser API: pricing, parameters and code examples

`adyntel/meta-ads-library-advertiser` · data API · Adyntel · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.112 per call · **Modes:** sync

Read one page of Facebook and Instagram ads for a company domain or a Facebook page.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.112)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "adyntel/meta-ads-library-advertiser"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('adyntel/meta-ads-library-advertiser', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("adyntel/meta-ads-library-advertiser", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "adyntel/meta-ads-library-advertiser", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/adyntel/meta-ads-library-advertiser` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `media_type` | string |  | Creative filter: image, meme, image_and_meme, video.  |
| `country_code` | string |  | One ISO country code, or ALL. A list of countries is a separate webhook job and is not accepted here.  |
| `facebook_url` | string |  | Facebook page URL starting with https://. return this or company_domain.  |
| `active_status` | string |  | inactive or all. Omit it for active ads only.  |
| `company_domain` | string |  | Company hostname, such as nike.com. No scheme, path, or www prefix. return this or facebook_url.  |
| `continuation_token` | string |  | Token from the previous page. One page is returned per call.  |

## Details

Ads in results. The page also has page_id, country_code, continuation_token, number_of_ads, and is_result_complete. A company lookup's recorded page uses ad objects.

### When to use

Read one page of Facebook and Instagram ads for a company domain or a Facebook page. 5 credits when results is not empty. An empty page and HTTP 204 cost nothing. return continuation_token for the next page.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/adyntel/meta-ads-library-advertiser" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_domain` | string | No | Company hostname, such as nike.com. No scheme, path, or www prefix. return this or facebook_url. |
| `facebook_url` | string | No | Facebook page URL starting with https://. return this or company_domain. |
| `country_code` | string | No | One ISO country code, or ALL. A list of countries is a separate webhook job and is not accepted here. |
| `continuation_token` | string | No | Token from the previous page. One page is returned per call. |
| `media_type` | string | No | Creative filter: image, meme, image_and_meme, video. |
| `active_status` | string | No | inactive or all. Omit it for active ads only. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "results": [
    {
      "ad_archive_id": "<ad_archive_id>",
      "page_id": "<page_id>",
      "page_name": "<page_name>",
      "is_active": false,
      "publisher_platform": [],
      "snapshot": {}
    }
  ]
}
```

### Notes

- Data comes from Adyntel and is returned as the source publishes it.

### Pricing

$0.112 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/adyntel/meta-ads-library-advertiser.json`](../../../catalog/models/adyntel/meta-ads-library-advertiser.json) · Store page: https://www.sandbase.ai/model/adyntel/meta-ads-library-advertiser
