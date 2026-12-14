# WIPO Brand Database Search Trademarks API: pricing, parameters and code examples

`wipo/search-trademarks` · data API · WIPO · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Start here to find trademark records and their st13 identifiers; pass an st13 to get_trademark for the full record.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Searches trademark records indexed across national and international intellectual property registers in the WIPO Global Brand Database. Accepts criteria including brand names, owner names, registration numbers, Nice classifications, offices, and statuses, combining all provided fields with AND logic. Returns paginated summary records containing unique ST.13 identifiers, key filing dates, classes, and status information.

### Use cases

- Locate the unique ST.13 identifier for a trademark to fetch its complete record via wipo/get-trademark.
- Monitor active trademark registrations and pending applications filed by specific corporate competitors.
- Screen proposed brand names across designated territories and Nice classes using fuzzy or phonetic matching.
- Retrieve aggregate filing distributions across trademark offices, Nice classes, and status types using facets.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wipo/search-trademarks" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"owner": "applicant"}'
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
  "count": 30,
  "facets": null,
  "next_cursor": "30",
  "observed_at_ms": 1797239604119,
  "query": {
    "criteria": [
      {
        "key": "applicant",
        "strategy": "Simple",
        "value": "applicant"
      }
    ],
    "rows": 30,
    "sort": "score desc"
  },
  "results": [
    {
      "applicant_country_codes": [],
      "applicants": [
        "applicant missing"
      ],
      "application_date": "1986-10-09",
      "application_number": "1374641",
      "brand_names": [
        "Le GRATIN du RAPE"
      ],
      "collection": "frtm",
      "designations": [
        "FR"
      ],
      "expiry_date": "1996-10-09",
      "kind": [
        "Individual"
      ],
      "logo_ids": [],
      "mark_feature": "Word",
      "nice_classes": [
        29
      ],
      "office": "FR",
      "record_url": "https://branddb.wipo.int/en/similarname/brand/FR501986001374641",
      "registration_date": "1987-03-20",
      "registration_number": "1374641",
      "score": 5.9097505,
      "st13": "FR501986001374641",
      "status": "Expired",
      "termination_date": null,
      "thumbnail_urls": [],
      "type": "TRADEMARK"
    }
  ],
  "start": 0,
  "total": 3066
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of trademark records returned in the current page. |
| `total` | The total number of trademark records matching the search criteria across all pages. |
| `next_cursor` | The offset token to pass in the next request's cursor parameter to fetch subsequent results, or null when at the end. |
| `results[].st13` | The unique WIPO standard ST.13 identifier for the trademark record. |
| `results[].brand_names[]` | The textual brand name or mark string associated with the record. |
| `results[].office` | The two-letter ISO country code or regional IP office identifier (e.g., FR, EM, WO) that registered or received the application. |
| `results[].status` | The current legal status of the trademark, such as Registered, Expired, or Pending. |
| `results[].nice_classes[]` | Integer classifications representing the Nice Classification categories assigned to the trademark's goods and services. |
| `results[].application_date` | The initial filing date for the application in YYYY-MM-DD format. |
| `results[].score` | The relevance ranking score calculated by the search engine for the result. |

### Notes

- Pagination is offset-based via the `cursor` parameter; pass the string returned in `next_cursor` to retrieve the next page, up to a maximum `rows` limit of 60 per request.
- Full details of an individual mark can be retrieved by passing `results[].st13` to [wipo/get-trademark](/apis/wipo/get-trademark).
- Setting `include_facets` to true calculates aggregate counts across owners, offices, and statuses for the entire query, but adds roughly 400 KB to the payload and should not be used on every page request.
- Offices accept two-letter ISO country codes as well as regional authorities like EM (EUIPO) or WO (Madrid System); query [wipo/get-coverage](/apis/wipo/get-coverage) to inspect supported registers.
- Data comes from WIPO Brand Database and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wipo/search-trademarks.json`](../../../catalog/models/wipo/search-trademarks.json) · Store page: https://www.sandbase.ai/model/wipo/search-trademarks
