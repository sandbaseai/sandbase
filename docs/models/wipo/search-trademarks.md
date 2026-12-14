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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 2,
  "facets": null,
  "next_cursor": "2",
  "observed_at_ms": 1791012835600,
  "query": {
    "criteria": [
      {
        "key": "brandName",
        "strategy": "Simple",
        "value": "nike"
      }
    ],
    "rows": 2,
    "sort": "score desc"
  },
  "results": [
    {
      "applicant_country_codes": [
        "US"
      ],
      "applicants": [
        "نايك إنوفيت سي . في"
      ],
      "application_date": "2018-01-01",
      "application_number": "QA/T/1/119782",
      "brand_names": [
        "NIKE"
      ],
      "collection": "qatm",
      "designations": [
        "QA"
      ],
      "expiry_date": "2028-01-01",
      "kind": [
        "Individual"
      ],
      "logo_ids": [
        "EED9DD50"
      ],
      "mark_feature": "Combined",
      "nice_classes": [
        35
      ],
      "office": "QA",
      "record_url": "https://branddb.wipo.int/en/similarname/brand/QA502018000119782",
      "registration_date": "2018-10-18",
      "registration_number": "119782",
      "score": 18.1302,
      "st13": "QA502018000119782",
      "status": "Registered",
      "termination_date": null,
      "thumbnail_urls": [
        "https://images.branddb.wipo.int/brands/qatm/QA502018000119782/EED9DD50-th.jpg"
      ],
      "type": "TRADEMARK"
    }
  ],
  "start": 0,
  "total": 14
}
```

### Notes

- Data comes from WIPO Brand Database and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wipo/search-trademarks.json`](../../../catalog/models/wipo/search-trademarks.json) · Store page: https://www.sandbase.ai/model/wipo/search-trademarks
