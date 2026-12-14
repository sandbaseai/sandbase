# French Company Search Get Company API: pricing, parameters and code examples

`recherche-entreprises/get-company` · data API · Recherche d'entreprises · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Due diligence or M&A screening on one French company: SIREN, headcount band, revenue and executives in one call.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "recherche-entreprises/get-company"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('recherche-entreprises/get-company', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("recherche-entreprises/get-company", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "recherche-entreprises/get-company", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/recherche-entreprises/get-company` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Alternative to siren: a pasted Annuaire des Entreprises link, https://annuaire-entreprises.data.gouv.fr/entreprise/<name>-<siren> or /etablissement/<siret>.  |
| `siren` | string |  | SIREN, 9 digits (spaces allowed, e.g. '542 051 180'); checked with the Luhn key. Pattern: ^\s*[0-9]{3}\s?[0-9]{3}\s?[0-9]{3}\s*$.  |

## Details

One French legal unit by SIREN (or a pasted annuaire-entreprises.data.gouv.fr link): name, legal name, acronym, legal form with label, NAF activity with label, salaried headcount band decoded to a range, INSEE category, creation and cessation dates, status, head office (SIRET, address, postcode, commune, department, region, coordinates, activity, headcount), establishment counts, executives as published (natural persons with role, birth year/month and nationality when the source posts them; legal entities such as auditors with their SIREN), latest published revenue and net income, VAT numbers, RNA id and public labels. not_found when the SIREN is unknown or not diffusible in open data.

### When to use

Due diligence or M&A screening on one French company: SIREN, headcount band, revenue and executives in one call. Use search_companies first when you only have a name.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/recherche-entreprises/get-company" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"siren": "344366315"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `siren` | string | No | SIREN, 9 digits (spaces allowed, e.g. '542 051 180'); checked with the Luhn key. Pattern: ^\s*[0-9]{3}\s?[0-9]{3}\s?[0-9]{3}\s*$. |
| `url` | string | No | Alternative to siren: a pasted Annuaire des Entreprises link, https://annuaire-entreprises.data.gouv.fr/entreprise/<name>-<siren> or /etablissement/<siret>. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "company": {
    "acronym": null,
    "activity": {
      "naf25_code": "69.20Y",
      "naf_code": "69.20Z",
      "naf_label": "Activités comptables",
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
    "created_on": "1987-12-11",
    "diffusion_status": "O",
    "establishments_count": 52,
    "executives": [
      {
        "birth_month": "1971-04",
        "birth_year": 1971,
        "first_names": "JEAN-ROCH MICHEL",
        "kind": "person",
        "last_name": "VARON",
        "name": null,
        "nationality": null,
        "role": "Président de SAS",
        "siren": null
      }
    ],
    "finances": [
      {
        "net_income": 14192161,
        "revenue": 257129495,
        "year": 2024
      }
    ],
    "head_office": {
      "address": "1 2 PLACE DES SAISONS 92400 COURBEVOIE",
      "closed_on": null,
      "commune": "COURBEVOIE",
      "commune_code": "92026",
      "created_on": "2012-01-01",
      "department": "92",
      "foreign_country": null,
      "headcount": {
        "band": "NN",
        "label": "Non-employer unit (no employees during the reference year)",
        "max": 0,
        "min": 0,
        "year": null
      },
      "is_head_office": true,
      "latitude": 48.8890440233734,
      "longitude": 2.2518609509217,
      "naf_code": "69.20Z",
      "postal_code": "92400",
      "region": "Île-de-France",
      "region_code": "11",
      "signs": [],
      "siret": "34436631500440",
      "status": "active",
      "trade_name": null
    },
    "headcount": {
      "band": "NN",
      "label": "Non-employer unit (no employees during the reference year)",
      "max": 0,
      "min": 0,
      "year": null
    },
    "labels": [
      "egapro"
    ],
    "legal_form": {
      "code": "5710",
      "label": "SAS, société par actions simplifiée"
    },
    "legal_name": "ERNST & YOUNG AUDIT",
    "name": "ERNST & YOUNG AUDIT",
    "open_establishments_count": 14,
    "siren": "344366315",
    "status": "active",
    "updated_at": "2026-12-13T09:49:22",
    "vat_numbers": [
      "FR69344366315"
    ]
  },
  "notice": "Source: API Recherche d'entreprises (DINUM, annuaire-entreprises.data.gouv.fr), compiled from INSEE Sirene, INPI RNE and other French public registers; Licen...",
  "observed_at_ms": 1797239616299,
  "source_url": "https://recherche-entreprises.api.gouv.fr/search?q=344366315&page=1&per_page=5"
}
```

### Notes

- Data comes from French Company Search and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/recherche-entreprises/get-company.json`](../../../catalog/models/recherche-entreprises/get-company.json) · Store page: https://www.sandbase.ai/model/recherche-entreprises/get-company
