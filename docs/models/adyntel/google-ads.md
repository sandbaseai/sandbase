# Adyntel Google Ads API: pricing, parameters and code examples

`adyntel/google-ads` · data API · Adyntel · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.112 per call · **Modes:** sync

Read one page of Google search, image, or video ads for a company domain.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.112)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "adyntel/google-ads", "company_domain": "tesla"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('adyntel/google-ads', {'company_domain': 'tesla'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("adyntel/google-ads", {
  "company_domain": "tesla"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "adyntel/google-ads", sandbase.Params{
	"company_domain": "tesla",
})
```

Same call via the path form: `POST /v1/api/adyntel/google-ads` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `media_type` | string |  | Creative filter: text, image, video. Omit it for every type. all is not a separate value on this call.  |
| `extract_text` | boolean |  | When true, include text read from the creatives. Costs one extra credit only when ads are returned. The Google guide spells this extract-text; this call sends extract_text.  |
| `company_domain` | string | yes | Company hostname, such as tesla.com.  |
| `continuation_token` | string |  | Token from the previous page. return the same filters again with it.  |

## Details

Ads in ads. The page also has continuation_token, country_code, and total_ad_count. total_ad_count 0 is an empty page and costs nothing.

### When to use

Read one page of Google search, image, or video ads for a company domain. 5 credits when ads is not empty, or 10 when extract_text is true and ads come back. An empty page, total_ad_count 0, and HTTP 204 cost nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/adyntel/google-ads" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_domain": "tesla"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_domain` | string | Yes | Company hostname, such as tesla.com. |
| `media_type` | string | No | Creative filter: text, image, video. Omit it for every type. all is not a separate value on this call. |
| `continuation_token` | string | No | Token from the previous page. return the same filters again with it. |
| `extract_text` | boolean | No | When true, include text read from the creatives. Costs one extra credit only when ads are returned. The Google guide spells this extract-text; this call sends extract_text. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ads": [
    {
      "advertiser_id": "<advertiser_id>",
      "advertiser_name": "<advertiser_name>",
      "creative_id": "<creative_id>",
      "format": "<format>",
      "start": "<start>",
      "last_seen": "<last_seen>",
      "original_url": "<original_url>",
      "variants": []
    }
  ]
}
```

### Notes

- Data comes from Adyntel and is returned as the source publishes it.

### Pricing

$0.112 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/adyntel/google-ads.json`](../../../catalog/models/adyntel/google-ads.json) · Store page: https://www.sandbase.ai/model/adyntel/google-ads
