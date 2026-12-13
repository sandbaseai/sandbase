# WIPO Brand Database Search Trademarks API: pricing, parameters and code examples

`wipo/search-trademarks` · data API · WIPO · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Start here to find trademark records and their st13 identifiers; pass an st13 to get_trademark for the full record.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wipo/search-trademarks"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wipo/search-trademarks', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("wipo/search-trademarks", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "wipo/search-trademarks", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/wipo/search-trademarks` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `rows` | number |  | Hits per page (the site uses 30; 60 is its maximum).  |
| `sort` | string |  | Sort order; `score desc` is relevance.  |
| `owner` | string |  | Applicant / holder name (brick `applicant`, embedded match).  |
| `cursor` | string |  | Offset of the next page as returned in `next_cursor`; omit for the first page. Pattern: ^[0-9]{1,7}$.  |
| `number` | string |  | Application or registration number as the office writes it (brick `number`, either field).  |
| `offices` | array |  | IP office codes, any of (brick `office`): ISO country codes plus EM (EUIPO), WO (Madrid). get_coverage lists every office.  |
| `statuses` | array |  | Record statuses, any of (brick `status`).  |
| `brand_name` | string |  | Mark text to search for (brick `brandName`).  |
| `designations` | array |  | Designated territory codes, any of (brick `designation`).  |
| `nice_classes` | array |  | Nice classes the record must all carry (brick `niceClass`, all_of).  |
| `goods_services` | string |  | Goods and services text (brick `goodsServices`).  |
| `include_facets` | boolean |  | Also return aggregate counts (owner, applicant country, office, designation, Nice class, status, mark feature, kind, type) for the whole result set. Adds ~400 KB upstream; request it once, not on every page.  |
| `brand_name_strategy` | string |  | How the brand name is matched: Simple = embedded (the site's default), Fuzzy, Phonetic, Stemming, Terms = exact phrase.  |

## Details

Search trademark records in the WIPO Global Brand Database (POST /search). Combine a brand name (embedded, fuzzy, phonetic, stemming or exact-phrase match), an owner name, an application or registration number, goods and services text, Nice classes, IP offices, designated territories and statuses; all given criteria are ANDed. Pages of up to 60 hits with offset pagination; `include_facets` adds the aggregate counts the site's Explore view shows (owner, country, class, status...).

### When to use

Start here to find trademark records and their st13 identifiers; pass an st13 to get_trademark for the full record.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wipo/search-trademarks" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `brand_name` | string | No | Mark text to search for (brick `brandName`). |
| `brand_name_strategy` | string | No | How the brand name is matched: Simple = embedded (the site's default), Fuzzy, Phonetic, Stemming, Terms = exact phrase. |
| `cursor` | string | No | Offset of the next page as returned in `next_cursor`; omit for the first page. Pattern: ^[0-9]{1,7}$. |
| `designations` | array<string> | No | Designated territory codes, any of (brick `designation`). |
| `goods_services` | string | No | Goods and services text (brick `goodsServices`). |
| `include_facets` | boolean | No | Also return aggregate counts (owner, applicant country, office, designation, Nice class, status, mark feature, kind, type) for the whole result set. Adds ~400 KB upstream; request it once, not on every page. |
| `nice_classes` | array<number> | No | Nice classes the record must all carry (brick `niceClass`, all_of). |
| `number` | string | No | Application or registration number as the office writes it (brick `number`, either field). |
| `offices` | array<string> | No | IP office codes, any of (brick `office`): ISO country codes plus EM (EUIPO), WO (Madrid). get_coverage lists every office. |
| `owner` | string | No | Applicant / holder name (brick `applicant`, embedded match). |
| `rows` | number | No | Hits per page (the site uses 30; 60 is its maximum). |
| `sort` | string | No | Sort order; `score desc` is relevance. |
| `statuses` | array<string> | No | Record statuses, any of (brick `status`). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "821f6a5a7dfa586e29499cb4d1021772c8b9a8b25419df87be98ea340cd5409d",
      "capability": "intellectual-property/search_trademarks",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: give at least one of brand_name, owner, number, goods_services, nice_classes, offices, designations, statuses",
        "status": 400
      },
      "feedbackRef": "aUfK3Ekn5oj",
      "feedbackToken": "v1.WyI4MjFmNmE1YTdkZmE1ODZlMjk0OTljYjRkMTAyMTc3MmM4YjlhOGIyNTQxOWRmODdiZTk4ZWEzNDBjZDU0MDlkIiwiYnJhbmRkYi13aXBvLWludCIsImludGVsbGVjdHVhbC1wcm9wZXJ0eS9zZWFyY2...",
      "provider": "branddb-wipo-int",
      "providerRequestId": "9876c44b-2c99-4728-9607-1eb84f2ee550",
      "workflowRunId": "9876c44b-2c99-4728-9607-1eb84f2ee550"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from WIPO Brand Database through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wipo/search-trademarks.json`](../../../catalog/models/wipo/search-trademarks.json) · Store page: https://www.sandbase.ai/model/wipo/search-trademarks
