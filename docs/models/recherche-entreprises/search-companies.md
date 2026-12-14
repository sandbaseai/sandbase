# French Company Search Companies API: pricing, parameters and code examples

`recherche-entreprises/search-companies` · data API · Recherche d'entreprises · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Screening and prospect lists of French companies: e.g.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "recherche-entreprises/search-companies"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('recherche-entreprises/search-companies', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("recherche-entreprises/search-companies", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "recherche-entreprises/search-companies", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/recherche-entreprises/search-companies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Free text over company names, addresses and executive or elected-official names, or a direct SIREN (9 digits) / SIRET (14 digits) lookup. At least 3 characters unless a filter is also given.  |
| `page` | number |  | Page number (1-based). Pass `next_page` from the previous answer. page * per_page may not exceed 10,000.  |
| `labels` | array |  | Only units carrying all these public labels: ess (social and solidarity economy), sole_proprietorship (entreprise individuelle), association, local_authority (collectivité territoriale), mission_company (société à…  |
| `status` | string |  | Administrative state of the legal unit in Sirene.  |
| `regions` | array |  | INSEE region codes; matches units with an establishment there: 01 Guadeloupe, 02 Martinique, 03 Guyane, 04 La Réunion, 06 Mayotte, 11 Île-de-France, 24 Centre-Val de Loire, 27 Bourgogne-Franche-Comté, 28 Normandie, 32…  |
| `per_page` | number |  | Results per page, 1-25 (API cap).  |
| `naf_codes` | array |  | Main activity of the legal unit, NAF rév. 2 / APE codes such as 62.01Z (6201Z accepted). Any of them matches.  |
| `departments` | array |  | Department codes (01-95, 2A, 2B, 971-976); matches units with an establishment there.  |
| `legal_forms` | array |  | INSEE legal categories (catégorie juridique, 4 digits): e.g. 5710 SAS, 5720 SASU, 5499 SARL, 5498 EURL, 5599/5699 SA, 5800 SE, 1000 sole proprietor, 9220 association.  |
| `person_type` | string |  | Restrict the person filters to executives (dirigeants) or local elected officials (élus).  |
| `revenue_max` | number |  | Maximum revenue of the latest published accounts, euros.  |
| `revenue_min` | number |  | Minimum revenue (chiffre d'affaires) of the latest published accounts, euros. Units without published accounts never match.  |
| `naf_sections` | array |  | NAF sections of the main activity: A agriculture, B mining, C manufacturing, D energy, E water/waste, F construction, G wholesale/retail trade, H transport, I accommodation/food, J information/communication, K…  |
| `postal_codes` | array |  | Postal codes; matches legal units with at least one establishment there.  |
| `sort_by_size` | boolean |  | true: order by company size (number of establishments) instead of relevance.  |
| `commune_codes` | array |  | INSEE commune codes (5 characters, e.g. 75056 Paris, 2A004 Ajaccio); matches units with an establishment there.  |
| `net_income_max` | number |  | Maximum net income of the latest published accounts, euros.  |
| `net_income_min` | number |  | Minimum net income (résultat net) of the latest published accounts, euros (negative allowed).  |
| `headcount_bands` | array |  | INSEE salaried headcount bands of the legal unit: NN none, 00 zero at year end, 01 1-2, 02 3-5, 03 6-9, 11 10-19, 12 20-49, 21 50-99, 22 100-199, 31 200-249, 32 250-499, 41 500-999, 42 1,000-1,999, 51 2,000-4,999, 52…  |
| `person_last_name` | string |  | Last name of an executive (dirigeant) or local elected official.  |
| `company_categories` | array |  | INSEE company category: PME (SME), ETI (mid-cap), GE (large enterprise).  |
| `person_first_names` | string |  | First name(s) of an executive or elected official.  |
| `person_birth_date_max` | string |  | Latest birth date of an executive or elected official (YYYY-MM). For 'executive aged 60+' in October 2026, pass 1966-10. Pattern: ^[0-9]{4}-(0[1-9]\|1[0-2])(-[0-9]{2})?$.  |
| `person_birth_date_min` | string |  | Earliest birth date of an executive or elected official (YYYY-MM; a day is accepted and ignored). For 'executive under 40' in 2026, pass 1986-11. Pattern: ^[0-9]{4}-(0[1-9]\|1[0-2])(-[0-9]{2})?$.  |

## Details

This API searches French legal units (unités légales) across the Sirene and RNE registers. It accepts text search terms like company names, SIREN numbers, or executive names, alongside filters for NAF industry codes, headcount bands, administrative geography, public labels, financial metrics, and executive age ranges. Responses contain full corporate profiles including head office coordinates, executive rosters, recent revenue and net income, and matching establishments.

### Use cases

- Build targeted B2B prospect lists filtered by NAF activity code, region, and minimum revenue.
- Identify corporate acquisition targets by filtering for specific industry sections and executives born before a specific year.
- Screen for suppliers holding public certifications such as RGE, ESS, or Qualiopi within designated departments.
- Resolve company names or executive identities to official SIREN identifiers for corporate onboarding and KYC.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/recherche-entreprises/search-companies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"q": "TOTALENERGIES"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `commune_codes` | array<string> | No | INSEE commune codes (5 characters, e.g. 75056 Paris, 2A004 Ajaccio); matches units with an establishment there. |
| `company_categories` | array<string> | No | INSEE company category: PME (SME), ETI (mid-cap), GE (large enterprise). |
| `departments` | array<string> | No | Department codes (01-95, 2A, 2B, 971-976); matches units with an establishment there. |
| `headcount_bands` | array<string> | No | INSEE salaried headcount bands of the legal unit: NN none, 00 zero at year end, 01 1-2, 02 3-5, 03 6-9, 11 10-19, 12 20-49, 21 50-99, 22 100-199, 31 200-249, 32 250-499, 41 500-999, 42 1,000-1,999, 51 2,000-4,999, 52 5,000-9,999, 53 10,000+. For '50+ employees' pass 21 through 53. |
| `labels` | array<string> | No | Only units carrying all these public labels: ess (social and solidarity economy), sole_proprietorship (entreprise individuelle), association, local_authority (collectivité territoriale), mission_company (société à mission), public_administration, rge (RGE environmental certification), qualiopi (training quality), organic (Agence Bio), training_organization, siae (work-integration structure), finess (health/social facility), living_heritage (Entreprise du Patrimoine Vivant), entertainment_contractor (licence d'entrepreneur de spectacles), responsible_purchasing (RFAR label), alim_confiance (food-safety inspection published), uai (education establishment), egapro (gender salary-equality index published), collective_agreement (collective agreement IDCC on file). |
| `legal_forms` | array<string> | No | INSEE legal categories (catégorie juridique, 4 digits): e.g. 5710 SAS, 5720 SASU, 5499 SARL, 5498 EURL, 5599/5699 SA, 5800 SE, 1000 sole proprietor, 9220 association. |
| `naf_codes` | array<string> | No | Main activity of the legal unit, NAF rév. 2 / APE codes such as 62.01Z (6201Z accepted). Any of them matches. |
| `naf_sections` | array<string> | No | NAF sections of the main activity: A agriculture, B mining, C manufacturing, D energy, E water/waste, F construction, G wholesale/retail trade, H transport, I accommodation/food, J information/communication, K finance/insurance, L real estate, M professional/scientific/technical (incl. head offices 70.10Z), N administrative support, O public administration, P education, Q health/social, R arts/recreation, S other services, T households, U extraterritorial. |
| `net_income_max` | number | No | Maximum net income of the latest published accounts, euros. |
| `net_income_min` | number | No | Minimum net income (résultat net) of the latest published accounts, euros (negative allowed). |
| `page` | number | No | Page number (1-based). Pass `next_page` from the previous answer. page * per_page may not exceed 10,000. |
| `per_page` | number | No | Results per page, 1-25 (API cap). |
| `person_birth_date_max` | string | No | Latest birth date of an executive or elected official (YYYY-MM). For 'executive aged 60+' in October 2026, pass 1966-10. Pattern: ^[0-9]{4}-(0[1-9]/1[0-2])(-[0-9]{2})?$. |
| `person_birth_date_min` | string | No | Earliest birth date of an executive or elected official (YYYY-MM; a day is accepted and ignored). For 'executive under 40' in 2026, pass 1986-11. Pattern: ^[0-9]{4}-(0[1-9]/1[0-2])(-[0-9]{2})?$. |
| `person_first_names` | string | No | First name(s) of an executive or elected official. |
| `person_last_name` | string | No | Last name of an executive (dirigeant) or local elected official. |
| `person_type` | string | No | Restrict the person filters to executives (dirigeants) or local elected officials (élus). |
| `postal_codes` | array<string> | No | Postal codes; matches legal units with at least one establishment there. |
| `q` | string | No | Free text over company names, addresses and executive or elected-official names, or a direct SIREN (9 digits) / SIRET (14 digits) lookup. At least 3 characters unless a filter is also given. |
| `regions` | array<string> | No | INSEE region codes; matches units with an establishment there: 01 Guadeloupe, 02 Martinique, 03 Guyane, 04 La Réunion, 06 Mayotte, 11 Île-de-France, 24 Centre-Val de Loire, 27 Bourgogne-Franche-Comté, 28 Normandie, 32 Hauts-de-France, 44 Grand Est, 52 Pays de la Loire, 53 Bretagne, 75 Nouvelle-Aquitaine, 76 Occitanie, 84 Auvergne-Rhône-Alpes, 93 Provence-Alpes-Côte d'Azur, 94 Corse. |
| `revenue_max` | number | No | Maximum revenue of the latest published accounts, euros. |
| `revenue_min` | number | No | Minimum revenue (chiffre d'affaires) of the latest published accounts, euros. Units without published accounts never match. |
| `sort_by_size` | boolean | No | true: order by company size (number of establishments) instead of relevance. |
| `status` | string | No | Administrative state of the legal unit in Sirene. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "next_page": 2,
  "notice": "Source: API Recherche d'entreprises (DINUM, annuaire-entreprises.data.gouv.fr), compiled from INSEE Sirene, INPI RNE and other French public registers; Licen...",
  "observed_at_ms": 1797262268926,
  "page": 1,
  "per_page": 10,
  "results": [
    {
      "acronym": null,
      "activity": {
        "naf25_code": "35.12Y",
        "naf_code": "35.11Z",
        "naf_label": "Production d’électricité",
        "section": "D",
        "section_label": "Production et distribution d'électricité, de gaz, de vapeur et d'air conditionné"
      },
      "association_id": null,
      "category": {
        "code": "GE",
        "label": "Large enterprise (GE)",
        "year": 2024
      },
      "ceased_on": null,
      "created_on": "2011-11-30",
      "diffusion_status": "O",
      "establishments_count": 22,
      "executives": [
        {
          "birth_month": null,
          "birth_year": null,
          "first_names": null,
          "kind": "company",
          "last_name": null,
          "name": "TOTALENERGIES RENOUVELABLES FRANCE",
          "nationality": null,
          "role": "Président de SAS",
          "siren": "434836276"
        }
      ],
      "finances": [
        {
          "net_income": 95471,
          "revenue": 1000050,
          "year": 2024
        }
      ],
      "head_office": {
        "address": "ZAC DE MAZERAN 74 RUE LIEUTENANT DE MONTCABRIER 34500 BEZIERS",
        "closed_on": null,
        "commune": "BEZIERS",
        "commune_code": "34032",
        "created_on": "2021-11-25",
        "department": "34",
        "foreign_country": null,
        "headcount": {
          "band": "NN",
          "label": "Non-employer unit (no employees during the reference year)",
          "max": 0,
          "min": 0,
          "year": null
        },
        "is_head_office": true,
        "latitude": 43.3623912239991,
        "longitude": 3.25090408933289,
        "naf_code": "35.11Z",
        "postal_code": "34500",
        "region": "Occitanie",
        "region_code": "76",
        "signs": [],
        "siret": "53861245800199",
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
        "ess"
      ],
      "legal_form": {
        "code": "5710",
        "label": "SAS, société par actions simplifiée"
      },
      "legal_name": "TOTALENERGIES SOLAR FRANCE",
      "matching_establishments": [
        {
          "address": "RUE DES VIGNES ROUGES 74500 PUBLIER",
          "closed_on": null,
          "commune": "PUBLIER",
          "commune_code": "74218",
          "created_on": "2018-12-19",
          "department": "74",
          "foreign_country": null,
          "headcount": {
            "band": "NN",
            "label": "Non-employer unit (no employees during the reference year)",
            "max": 0,
            "min": 0,
            "year": null
          },
          "is_head_office": false,
          "latitude": 46.389583625,
          "longitude": 6.5153760357,
          "naf_code": "35.11Z",
          "postal_code": "74500",
          "region": "Auvergne-Rhône-Alpes",
          "region_code": "84",
          "signs": [],
          "siret": "53861245800033",
          "status": "active",
          "trade_name": null
        }
      ],
      "name": "TOTALENERGIES SOLAR FRANCE",
      "open_establishments_count": 18,
      "siren": "538612458",
      "status": "active",
      "updated_at": "2026-12-14T09:06:41",
      "vat_numbers": [
        "FR37538612458"
      ]
    }
  ],
  "source_url": "https://recherche-entreprises.api.gouv.fr/search?q=TOTALENERGIES&page=1&per_page=10",
  "total_pages": 65,
  "total_results": 644
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page` | The page index to pass in the next request to continue iterating through results, or null when on the last page. |
| `results[].siren` | The nine-digit French national identification number uniquely identifying the legal unit. |
| `results[].activity.naf_code` | The primary activity code (NAF rév. 2) assigned to the legal unit, such as '35.11Z'. |
| `results[].category.code` | The INSEE company size category, such as PME (small/medium), ETI (mid-cap), or GE (large enterprise). |
| `results[].finances[].revenue` | The total revenue declared in the company's latest annual accounts, expressed in euros. |
| `results[].headcount.band` | The INSEE salaried headcount classification code representing an employment range (e.g., 'NN' for non-employer or '42' for 1,000 to 1,999 employees). |
| `results[].head_office.siret` | The 14-digit SIRET identifier for the legal unit's registered head office establishment. |
| `results[].head_office.latitude` | The geographic latitude of the head office location in decimal degrees. |
| `results[].executives[].role` | The legal title or administrative function held by the executive within the organization. |
| `results[].matching_establishments[].siret` | The 14-digit SIRET identifier of an individual branch or facility that matched the query parameters. |

### Notes

- Pagination is configured using `page` and `per_page` (maximum 25 per request), with an overall query depth limit of 10,000 results (`page * per_page ≤ 10,000`).
- Executive birth date parameters require the format `YYYY-MM` or `YYYY-MM-DD`, with the day component ignored when evaluating age criteria.
- Retrieve the complete, standalone record for any discovered legal entity by passing its SIREN identifier to [recherche-entreprises/get-company](/apis/recherche-entreprises/get-company).
- Data comes from French Company Search and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/recherche-entreprises/search-companies.json`](../../../catalog/models/recherche-entreprises/search-companies.json) · Store page: https://www.sandbase.ai/model/recherche-entreprises/search-companies
