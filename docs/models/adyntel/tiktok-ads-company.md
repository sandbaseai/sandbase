# Adyntel Tiktok Ads Company API: pricing, parameters and code examples

`adyntel/tiktok-ads-company` · data API · Adyntel · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.112 per call · **Modes:** sync

Read TikTok brand ads for a company domain.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.112)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "adyntel/tiktok-ads-company", "company_domain": "gymshark"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('adyntel/tiktok-ads-company', {'company_domain': 'gymshark'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("adyntel/tiktok-ads-company", {
  "company_domain": "gymshark"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "adyntel/tiktok-ads-company", sandbase.Params{
	"company_domain": "gymshark",
})
```

Same call via the path form: `POST /v1/api/adyntel/tiktok-ads-company` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `company_domain` | string | yes | The brand's own hostname, such as gymshark.com. tiktok.com is rejected.  |
| `influencer_ads` | boolean |  | When true, also return influencers posting sponsored content, each with a sample ad. Costs one extra credit when any ads come back.  |

## Details

Brand ads in brand_ads. The page also has handle, advertiser_data, and continuation_tokens. influencers is present only when influencer_ads was true.

### When to use

Read TikTok brand ads for a company domain. 5 credits when brand ads come back, or 10 when influencer_ads is true and ads come back. HTTP 204 and a page with no ads cost nothing. The next-page token is returned but is not sent back on this call.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/adyntel/tiktok-ads-company" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_domain": "gymshark"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_domain` | string | Yes | The brand's own hostname, such as gymshark.com. tiktok.com is rejected. |
| `influencer_ads` | boolean | No | When true, also return influencers posting sponsored content, each with a sample ad. Costs one extra credit when any ads come back. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "brand_ads": [
    {
      "aweme_id": "<aweme_id>",
      "url": "<url>",
      "desc": "<desc>",
      "is_ad": false,
      "region": "<region>",
      "stats": {}
    }
  ]
}
```

### Notes

- Data comes from Adyntel and is returned as the source publishes it.

### Pricing

$0.112 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/adyntel/tiktok-ads-company.json`](../../../catalog/models/adyntel/tiktok-ads-company.json) · Store page: https://www.sandbase.ai/model/adyntel/tiktok-ads-company
