# French Company Search Search Near Point API: pricing, parameters and code examples

`recherche-entreprises/search-near-point` · data API · Recherche d'entreprises · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Local market mapping: which companies operate establishments around an address or coordinates, e.g.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "recherche-entreprises/search-near-point", "lat": 10, "long": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('recherche-entreprises/search-near-point', {'lat': 10, 'long': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("recherche-entreprises/search-near-point", {
  "lat": 10,
  "long": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "recherche-entreprises/search-near-point", sandbase.Params{
	"lat": 10,
	"long": 10,
})
```

Same call via the path form: `POST /v1/api/recherche-entreprises/search-near-point` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `lat` | number | yes | Latitude (WGS84) of the centre point.  |
| `long` | number | yes | Longitude (WGS84) of the centre point.  |
| `page` | number |  | Page number (1-based). Pass `next_page` from the previous answer. page * per_page may not exceed 10,000.  |
| `per_page` | number |  | Results per page, 1-25 (API cap).  |
| `naf_codes` | array |  | Main activity of the legal unit, NAF rév. 2 / APE codes such as 70.10Z (7010Z accepted); any of them matches. The API applies it to the unit, not to the establishment in the radius (each matching establishment reports…  |
| `radius_km` | number |  | Search radius in km, up to 50.  |
| `naf_sections` | array |  | NAF sections of the main activity: A agriculture, B mining, C manufacturing, D energy, E water/waste, F construction, G wholesale/retail trade, H transport, I accommodation/food, J information/communication, K…  |
| `sort_by_size` | boolean |  | true: order by company size (number of establishments) instead of relevance.  |

## Details

French legal units with at least one establishment within a radius (up to 50 km) of a point, optionally filtered by the unit's NAF activity code or section. Each result is the full company record plus the establishments that fall in the radius (address, coordinates, activity, headcount band, status). 10 per page by default (25 max), `next_page` continues; at most 10,000 results.

### When to use

Local market mapping: which companies operate establishments around an address or coordinates, e.g. restaurant companies (56.10A) within 1 km of a site, or groups whose head-office activity (70.10Z) has offices in a business district.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/recherche-entreprises/search-near-point" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"lat": 10, "long": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `lat` | number | Yes | Latitude (WGS84) of the centre point. |
| `long` | number | Yes | Longitude (WGS84) of the centre point. |
| `naf_codes` | array<string> | No | Main activity of the legal unit, NAF rév. 2 / APE codes such as 70.10Z (7010Z accepted); any of them matches. The API applies it to the unit, not to the establishment in the radius (each matching establishment reports its own naf_code). |
| `naf_sections` | array<string> | No | NAF sections of the main activity: A agriculture, B mining, C manufacturing, D energy, E water/waste, F construction, G wholesale/retail trade, H transport, I accommodation/food, J information/communication, K finance/insurance, L real estate, M professional/scientific/technical (incl. head offices 70.10Z), N administrative support, O public administration, P education, Q health/social, R arts/recreation, S other services, T households, U extraterritorial. |
| `page` | number | No | Page number (1-based). Pass `next_page` from the previous answer. page * per_page may not exceed 10,000. |
| `per_page` | number | No | Results per page, 1-25 (API cap). |
| `radius_km` | number | No | Search radius in km, up to 50. |
| `sort_by_size` | boolean | No | true: order by company size (number of establishments) instead of relevance. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "next_page": null,
  "notice": "Source: API Recherche d'entreprises (DINUM, annuaire-entreprises.data.gouv.fr), compiled from INSEE Sirene, INPI RNE and other French public registers; Licen...",
  "observed_at_ms": 1791536460000,
  "page": 1,
  "per_page": 25,
  "results": [
    {
      "acronym": null,
      "activity": {
        "naf25_code": "70.10Y",
        "naf_code": "70.10Z",
        "naf_label": "Activités des sièges sociaux",
        "section": "M",
        "section_label": "Activités spécialisées, scientifiques et techniques"
      },
      "association_id": null,
      "category": {
        "code": "GE",
        "label": "Large enterprise (GE)",
        "year": 2024
      },
      "ceased_on": null,
      "created_on": "1954-01-01",
      "diffusion_status": "O",
      "establishments_count": 1568,
      "executives": [
        {
          "birth_month": "1962-01",
          "birth_year": 1962,
          "first_names": "PRENOM1",
          "kind": "person",
          "last_name": "NOM1",
          "name": null,
          "nationality": null,
          "role": "Président de SAS",
          "siren": null
        }
      ],
      "finances": [
        {
          "net_income": 761671037,
          "revenue": 840807354,
          "year": 2025
        }
      ],
      "head_office": {
        "address": "TOUR TOTAL 24 COURS MICHELET 92800 PUTEAUX",
        "closed_on": null,
        "commune": "PUTEAUX",
        "commune_code": "92062",
        "created_on": "1993-01-01",
        "department": "92",
        "foreign_country": null,
        "headcount": {
          "band": "41",
          "label": "500 to 999 employees",
          "max": 999,
          "min": 500,
          "year": 2024
        },
        "is_head_office": true,
        "latitude": 48.888371966,
        "longitude": 2.2452570987,
        "naf_code": "70.10Z",
        "postal_code": "92800",
        "region": "Île-de-France",
        "region_code": "11",
        "signs": [],
        "siret": "54203492116871",
        "status": "active",
        "trade_name": null
      },
      "headcount": {
        "band": "42",
        "label": "1,000 to 1,999 employees",
        "max": 1999,
        "min": 1000,
        "year": 2024
      },
      "labels": [
        "egapro"
      ],
      "legal_form": {
        "code": "5710",
        "label": "SAS, société par actions simplifiée"
      },
      "legal_name": "TOTALENERGIES MARKETING SERVICES",
      "matching_establishments": [
        {
          "address": "COUPOLE 2 PLACE JEAN MILLIER 92400 COURBEVOIE",
          "closed_on": null,
          "commune": "COURBEVOIE",
          "commune_code": "92026",
          "created_on": "2025-01-01",
          "department": "92",
          "foreign_country": null,
          "headcount": {
            "band": "NN",
            "label": "Non-employer unit (no employees during the reference year)",
            "max": 0,
            "min": 0,
            "year": null
          },
          "is_head_office": false,
          "latitude": 48.8927656039865,
          "longitude": 2.24349467752444,
          "naf_code": "46.71Z",
          "postal_code": "92400",
          "region": "Île-de-France",
          "region_code": "11",
          "signs": [],
          "siret": "54203492121699",
          "status": "active",
          "trade_name": null
        }
      ],
      "name": "TOTALENERGIES MARKETING SERVICES",
      "open_establishments_count": 15,
      "siren": "542034921",
      "status": "active",
      "updated_at": "2026-10-08T09:05:45",
      "vat_numbers": [
        "FR73542034921"
      ]
    }
  ],
  "source_url": "https://recherche-entreprises.api.gouv.fr/near_point?lat=48.892594&long=2.243059&radius=0.05&activite_principale=70.10Z&page=1&per_page=25",
  "total_pages": 1,
  "total_results": 9
}
```

### Notes

- Data comes from French Company Search through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/recherche-entreprises/search-near-point.json`](../../../catalog/models/recherche-entreprises/search-near-point.json) · Store page: https://www.sandbase.ai/model/recherche-entreprises/search-near-point
