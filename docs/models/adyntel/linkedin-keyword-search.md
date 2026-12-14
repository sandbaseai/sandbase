# Adyntel Linkedin Keyword Search API: pricing, parameters and code examples

`adyntel/linkedin-keyword-search` · data API · Adyntel · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.112 per call · **Modes:** sync

Search the LinkedIn ad library by keyword and read one page.

## Pricing

- **$0.112 per call** (USD)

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

Ads in ads. The page also has total_ads, has_more, and continuation_token.

### When to use

Search the LinkedIn ad library by keyword and read one page. 5 credits when ads is not empty. An empty page and HTTP 204 cost nothing.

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
Machine-readable: [`catalog/models/adyntel/linkedin-keyword-search.json`](../../../catalog/models/adyntel/linkedin-keyword-search.json) · Store page: https://www.sandbase.ai/model/adyntel/linkedin-keyword-search
