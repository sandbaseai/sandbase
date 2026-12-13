# Alibaba B2b Search API: pricing, parameters and code examples

`alibaba/b2b-search` · data API · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Find wholesale products and suppliers in Alibaba's public keyword search (/trade/search, relevance-ranked, up to 48 offers per page with a few sponsored placements first).

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/b2b-search", "query": "ceramic mug"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/b2b-search', {'query': 'ceramic mug'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("alibaba/b2b-search", {
  "query": "ceramic mug"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "alibaba/b2b-search", sandbase.Params{
	"query": "ceramic mug",
})
```

Same call via the path form: `POST /v1/api/alibaba/b2b-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Query.  |
| `cursor` | string |  | Opaque continuation token: pass next_cursor from a previous search response unchanged, with the same query (it also encodes which listing that response came from). Omit for the first page.  |
| `exact_model` | boolean |  | Keep only offers whose title contains every model or part-number token of the query (such as RS-365PH or i7-12700; case, hyphens, dots and spaces ignored, so RS 365PH matches). Offers removed are counted in…  |

## Details

Find wholesale products and suppliers in Alibaba's public keyword search (/trade/search, relevance-ranked, up to 48 offers per page with a few sponsored placements first). When Alibaba answers the search with a verification challenge or its client-rendered Deep Search page (no offers in the HTML), the first page falls back to the sponsored /premium/<keyword>.html listing (40 offers per page, loose keyword matching) with a sponsored_listing warning. Offers carry source price strings and MOQ, not normalized price or verified inventory. Pass the returned next_cursor as cursor for the next page; pages 1-50 are served, so has_more is false past page 50 even when source_total is larger. Narrow the query to reach offers beyond that. Each offer's model_match says whether its title contains the query's model tokens, and exact_model keeps only those offers.

### When to use

Find wholesale products and suppliers in Alibaba's public keyword search (/trade/search, relevance-ranked, up to 48 offers per page with a few sponsored placements first). When Alibaba answers the search with a verification challenge or its client-rendered Deep Search page (no offers in the HTML), the first page falls back to the sponsored /premium/<keyword>.html listing (40 offers per page, loose keyword matching) with a sponsored_listing warning. Offers carry source price strings and MOQ, not normalized price or verified inventory. Pass the returned next_cursor as cursor for the next page; pages 1-50 are served, so has_more is false past page 50 even when source_total is larger. Narrow the query to reach offers beyond that.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba/b2b-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "ceramic mug"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | Opaque continuation token: pass next_cursor from a previous search response unchanged, with the same query (it also encodes which listing that response came from). Omit for the first page. |
| `exact_model` | boolean | No | Keep only offers whose title contains every model or part-number token of the query (such as RS-365PH or i7-12700; case, hyphens, dots and spaces ignored, so RS 365PH matches). Offers removed are counted in dropped_by_model. Fails with not_found (issue no_exact_model_match at /exact_model) when it empties the first page, and with invalid_input when the query has no model token. Containment, so i7-12700 also keeps i7-12700K; it checks titles only, not compatibility. |
| `query` | string | Yes | Query. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "complete": false,
  "has_more": true,
  "model_tokens": [],
  "next_cursor": "p2",
  "observed_at_ms": 1797150521461,
  "page": 1,
  "query": "ceramic mug",
  "records": [
    {
      "display_currency": null,
      "display_price": "US $0.06-$0.65",
      "id": "1601672171754",
      "minimum_order_text": "1 box",
      "model_match": null,
      "supplier_country": "CN",
      "supplier_name": "Guangzhou Jinguan Printing Co., Ltd.",
      "title": "Ceramic Coffee Cup Set Paper Gift Box Rigid Cardboard Box For Birthday Gift Women Friend Housewarming Present",
      "url": "https://www.alibaba.com/product-detail/Ceramic-Coffee-Cup-Set-Paper-Gift_1601672171754.html"
    }
  ],
  "source_total": 185121,
  "source_url": "https://www.alibaba.com/premium/ceramic_mug.html"
}
```

### Notes

- Data comes from Alibaba through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba/b2b-search.json`](../../../catalog/models/alibaba/b2b-search.json) · Store page: https://www.sandbase.ai/model/alibaba/b2b-search
