# INPI Search Trademarks API: pricing, parameters and code examples

`inpi/search-trademarks` · data API · INPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find trademarks by name, owner or Nice class, e.g.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "inpi/search-trademarks"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('inpi/search-trademarks', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("inpi/search-trademarks", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "inpi/search-trademarks", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/inpi/search-trademarks` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Full-text query over mark name, applicants and representatives (the site's search box). Give `q` or `mark_name`.  |
| `page` | number |  | 1-based page; page * per_page must stay within the source's 10000-hit window.  |
| `sort` | string |  | Sort.  |
| `order` | string |  | Sort direction; defaults to desc for date sorts and asc otherwise.  |
| `offices` | array |  | Restrict to offices; default all three.  |
| `per_page` | number |  | Hits per page (the site's own choices are 20, 50, 100).  |
| `statuses` | array |  | markCurrentStatusCode values exactly as the office labels them (e.g. 'Marque enregistrée', 'Registered').  |
| `mark_name` | string |  | Mark-name-only match (advanced search 'Nom de la marque'). Give `q` or `mark_name`.  |
| `nice_classes` | array |  | Nice classes 1-45; each is sent in every spelling the offices use (3, 03, 003).  |
| `mark_features` | array |  | markFeature values (Word, Figurative, 3-D, Sound, ...).  |

## Details

This API searches trademarks active in France, covering French national marks (FR), European Union trademarks (EM), and international registrations via WIPO (WO). Queries require either a general full-text query `q` or a mark-name-specific filter `mark_name`, with optional filters for Nice classes, offices, and registration statuses. Responses return matching trademark records, pagination counters, and source update timestamps.

### Use cases

- Check for conflicting brand names across French, EU, and WIPO trademark registers.
- Monitor new trademark applications filed by specific applicants or competitors.
- Find existing trademarks registered under specific Nice classes such as class 18 for leather goods.
- Retrieve trademark IDs to fetch detailed registration records using [inpi/get-trademarks](/apis/inpi/get-trademarks).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/inpi/search-trademarks" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"q": "CHANEL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `mark_features` | array<string> | No | markFeature values (Word, Figurative, 3-D, Sound, ...). |
| `mark_name` | string | No | Mark-name-only match (advanced search 'Nom de la marque'). Give `q` or `mark_name`. |
| `nice_classes` | array<string> | No | Nice classes 1-45; each is sent in every spelling the offices use (3, 03, 003). |
| `offices` | array<string> | No | Restrict to offices; default all three. |
| `order` | string | No | Sort direction; defaults to desc for date sorts and asc otherwise. |
| `page` | number | No | 1-based page; page * per_page must stay within the source's 10000-hit window. |
| `per_page` | number | No | Hits per page (the site's own choices are 20, 50, 100). |
| `q` | string | No | Full-text query over mark name, applicants and representatives (the site's search box). Give `q` or `mark_name`. |
| `sort` | string | No | Sort. |
| `statuses` | array<string> | No | markCurrentStatusCode values exactly as the office labels them (e.g. 'Marque enregistrée', 'Registered'). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 20,
  "items": [
    {
      "applicants": [
        {
          "city": "NEUILLY-SUR-SEINE",
          "country": "FR",
          "identifier": "542052766",
          "name": "CHANEL"
        }
      ],
      "application_date": "2026-10-27",
      "application_language": "fr",
      "application_number": "5313596",
      "expiry_date": "2036-10-27",
      "goods_services": [
        {
          "description": "Cuir et imitations du cuir, peaux d'animaux, sacs, sacs à main, sacs à bandoulière, pochettes (sacs à main de soirée), sacs de voyage, sacs à dos, bourses (s...",
          "nice_class": "18"
        }
      ],
      "holders": [
        {
          "city": null,
          "country": null,
          "identifier": "542052766",
          "name": "CHANEL"
        }
      ],
      "id": "FR5313596",
      "image_url": "https://data.inpi.fr/image/marques/FR5313596",
      "last_record_kind": "Publication",
      "mark_feature": "Word",
      "mark_kind": null,
      "mark_name": "COCO CLOCK",
      "nice_classes": [
        "18"
      ],
      "office": "FR",
      "opposition_period_end_date": "2027-01-20",
      "publication_date": "2026-11-20",
      "registration_date": null,
      "registration_number": null,
      "representatives": [],
      "status": "Demande publiée",
      "url": "https://data.inpi.fr/marques/FR5313596"
    }
  ],
  "kind": "trademark",
  "last_update": {
    "eu": "2026-12-11T04:32:51Z",
    "fr": "2026-12-11T04:29:40Z",
    "wo": "2026-12-11T04:37:13Z"
  },
  "next_page": 2,
  "observed_at_ms": 1797262486117,
  "page": 1,
  "per_page": 20,
  "source": "data.inpi.fr",
  "total": 2154,
  "total_relation": "eq"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of trademark items returned in the current response page. |
| `items[].id` | Unique trademark identifier prefixed by office code, such as FR5313596 or WO1954706. |
| `items[].mark_name` | The text or word element of the trademark. |
| `items[].office` | The issuing trademark authority, such as FR for France or WO for WIPO. |
| `items[].application_date` | The trademark filing date in ISO 8601 YYYY-MM-DD format. |
| `items[].status` | Current legal status string as reported by the trademark office, or null. |
| `items[].nice_classes[]` | List of Nice classification numbers associated with the trademark. |
| `items[].goods_services[].description` | Text description of goods and services covered within the specified Nice class. |
| `items[].image_url` | Direct URL pointing to the mark's visual asset hosted on data.inpi.fr. |
| `total` | Total count of matching trademarks found across all pages. |

### Notes

- Provide either `q` (searches mark names, applicants, and representatives) or `mark_name` (restricts to the word element).
- Pagination is 1-based, and the offset calculated as `page * per_page` must not exceed 10,000 results.
- Filter by Nice classes 1 through 45 using the `nice_classes` array, and restrict jurisdictions via the `offices` array (FR, EM, WO).
- Individual trademark IDs from `items[].id` can be looked up for full details using [inpi/get-trademarks](/apis/inpi/get-trademarks).
- Data comes from INPI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/inpi/search-trademarks.json`](../../../catalog/models/inpi/search-trademarks.json) · Store page: https://www.sandbase.ai/model/inpi/search-trademarks
