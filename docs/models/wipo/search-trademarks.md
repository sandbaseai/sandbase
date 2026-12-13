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

This API searches trademark records and identifier codes across the WIPO Global Brand Database. Requests require at least one filter, such as a brand name, owner, application or registration number, goods and services text, Nice classification, or territory. All provided search parameters are combined using logical AND operations.

### Use cases

- Find trademark records and obtain their st13 identifiers for detailed inspection.
- Search for existing trademarks using exact, fuzzy, phonetic, or stemmed brand matching across specific Nice classes.
- Monitor trademark filings and status changes associated with a specific company or applicant name.
- Identify brand registrations designated within specific national or regional intellectual property offices.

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

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique hex string identifying the query execution record. |
| `alexandria[].capability` | The capability string executed for the query, such as intellectual-property/search_trademarks. |
| `alexandria[].provider` | Identifier code of the data provider answering the search. |
| `alexandria[].providerRequestId` | UUID assigned to the provider-level query execution. |
| `alexandria[].workflowRunId` | UUID assigned to the overall workflow execution. |
| `alexandria[].error.code` | Error code string returned when input parameters fail validation. |
| `alexandria[].error.message` | Detailed explanation of why the input parameters were rejected. |
| `alexandria[].error.status` | HTTP status code associated with the execution error. |

### Notes

- You must provide at least one search parameter among brand_name, owner, number, goods_services, nice_classes, offices, designations, or statuses.
- Results support up to 60 hits per page using offset pagination; pass the returned next_cursor value into the cursor parameter for subsequent pages.
- Valid office codes include ISO country codes as well as EM for EUIPO and WO for WIPO Madrid, all of which can be checked using [wipo/get-coverage](/apis/wipo/get-coverage).
- Use the st13 identifier from search results to retrieve the full record with [wipo/get-trademark](/apis/wipo/get-trademark).
- Data comes from WIPO Brand Database and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wipo/search-trademarks.json`](../../../catalog/models/wipo/search-trademarks.json) · Store page: https://www.sandbase.ai/model/wipo/search-trademarks
