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

Search trademarks with effect in France: INPI national marks (FR), EU trade marks (EM/EUIPO) and international registrations (WO/Madrid) indexed by data.inpi.fr. Full-text `q` matches mark names, applicants and representatives; `mark_name` restricts the match to the mark's word element (the site's advanced-search field). Filter by Nice class, office, status and mark feature; sort by relevance, filing date or mark name; page through with `page`.

### When to use

Find trademarks by name, owner or Nice class, e.g. all FR/EM/WO marks named 'chanel' in class 3. Chain the returned `items[].id` into get_trademarks for the full record.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/inpi/search-trademarks" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 2,
  "items": [
    {
      "applicants": [
        {
          "city": "Neuilly-sur-Seine",
          "country": "FR",
          "identifier": "542052766",
          "name": "CHANEL"
        }
      ],
      "application_date": "2025-12-30",
      "application_language": "fr",
      "application_number": "5212927",
      "expiry_date": "2035-12-30",
      "goods_services": [
        {
          "description": "Produits cosmétiques et préparations de toilette non médicamenteux ; produits de parfumerie ; huiles essentielles ; eau de Cologne ; eau de parfum ; eau de t...",
          "nice_class": "3"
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
      "id": "FR5212927",
      "image_url": "https://data.inpi.fr/image/marques/FR5212927",
      "last_record_kind": "Enregistrement avec modification",
      "mark_feature": "Word",
      "mark_kind": null,
      "mark_name": "COCO CHANEL",
      "nice_classes": [
        "3"
      ],
      "office": "FR",
      "opposition_period_end_date": null,
      "publication_date": "2026-05-15",
      "registration_date": "2026-05-15",
      "registration_number": null,
      "representatives": [],
      "status": "Marque enregistrée",
      "url": "https://data.inpi.fr/marques/FR5212927"
    }
  ],
  "kind": "trademark",
  "last_update": {
    "eu": "2026-09-18T03:25:13Z",
    "fr": "2026-09-18T03:23:57Z",
    "wo": "2026-09-18T03:27:51Z"
  },
  "next_page": 2,
  "observed_at_ms": 1790188936672,
  "page": 1,
  "per_page": 2,
  "source": "data.inpi.fr",
  "total": 772,
  "total_relation": "eq"
}
```

### Notes

- Data comes from INPI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/inpi/search-trademarks.json`](../../../catalog/models/inpi/search-trademarks.json) · Store page: https://www.sandbase.ai/model/inpi/search-trademarks
