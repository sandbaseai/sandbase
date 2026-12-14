# Adyntel Meta Ads Library Search API: pricing, parameters and code examples

`adyntel/meta-ads-library-search` · data API · Adyntel · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.112 per call · **Modes:** sync

Search the Meta ad library by keyword and read one page.

## Pricing

- **$0.112 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "adyntel/meta-ads-library-search", "keyword": "running shoes"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('adyntel/meta-ads-library-search', {'keyword': 'running shoes'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("adyntel/meta-ads-library-search", {
  "keyword": "running shoes"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "adyntel/meta-ads-library-search", sandbase.Params{
	"keyword": "running shoes",
})
```

Same call via the path form: `POST /v1/api/adyntel/meta-ads-library-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Keyword to search in the Meta ad library.  |
| `country_code` | string |  | One ISO country code, or ALL.  |
| `continuation_token` | string |  | Token from the previous page.  |

## Details

Matches in results. A recorded search page nests each collation as an array of ad objects. The page also has query, country_code, continuation_token, number_of_ads, and is_result_complete.

### When to use

Search the Meta ad library by keyword and read one page. 5 credits when results is not empty. An empty page and HTTP 204 cost nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/adyntel/meta-ads-library-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "running shoes"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Keyword to search in the Meta ad library. |
| `country_code` | string | No | One ISO country code, or ALL. |
| `continuation_token` | string | No | Token from the previous page. |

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
Machine-readable: [`catalog/models/adyntel/meta-ads-library-search.json`](../../../catalog/models/adyntel/meta-ads-library-search.json) · Store page: https://www.sandbase.ai/model/adyntel/meta-ads-library-search
