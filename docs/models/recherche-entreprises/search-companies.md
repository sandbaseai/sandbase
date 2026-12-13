# French Company Search Companies API: pricing, parameters and code examples

`recherche-entreprises/search-companies` · data API · Recherche d'entreprises · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Screening and prospect lists of French companies: e.g.

## Pricing

- **$0.01 per call** (USD)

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

This API searches French legal units (unités légales) across the Sirene and RNE registries, returning full company profiles including NAF activity codes, headcount ranges, financial indicators, and registered establishments. Requests require at least a free-text search query or one structured filter such as location, legal form, activity code, or headcount band. It outputs matching company records with support for pagination up to 10,000 total results.

### Use cases

- Find a French company's SIREN identifier and registered head office from its commercial trade name.
- Generate B2B prospecting lists of IT service providers (NAF 62.02A) in Île-de-France with over 50 employees.
- Identify manufacturing firms whose primary executives are aged 60 or older for business succession targeting.
- Screen for certified social and solidarity economy (ESS) entities or training providers holding Qualiopi certification within a target department.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/recherche-entreprises/search-companies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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
  "alexandria": [
    {
      "alexandriaId": "f6115900e0d5a72bcc552ad7f368807dc90482e0285363d97c17457fda4d27cd",
      "capability": "companies/search_companies",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: give `q` or at least one filter",
        "status": 400
      },
      "feedbackRef": "a0sMb5xEl8-",
      "feedbackToken": "v1.WyJmNjExNTkwMGUwZDVhNzJiY2M1NTJhZDdmMzY4ODA3ZGM5MDQ4MmUwMjg1MzYzZDk3YzE3NDU3ZmRhNGQyN2NkIiwicmVjaGVyY2hlLWVudHJlcHJpc2VzLWFwaS1nb3V2LWZyIiwiY29tcGFuaWVzL3...",
      "provider": "recherche-entreprises-api-gouv-fr",
      "providerRequestId": "251d395b-e78e-404c-8ab8-fac6eddce8ce",
      "workflowRunId": "251d395b-e78e-404c-8ab8-fac6eddce8ce"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | Array containing processing metadata, execution status, and results or error details for the search request. |
| `alexandria[].alexandriaId` | Unique internal identifier for the execution record. |
| `alexandria[].capability` | The specific capability invoked, set to 'companies/search_companies'. |
| `alexandria[].error.code` | Machine-readable error string, such as 'invalid_option' when required query parameters are missing. |
| `alexandria[].error.message` | Human-readable explanation of why the query failed validation. |
| `alexandria[].error.status` | HTTP status code associated with the error condition (e.g., 400). |
| `alexandria[].provider` | Identifier of the upstream data source service handling the query. |
| `alexandria[].workflowRunId` | Unique trace identifier generated for the specific workflow execution run. |
| `creditsCost` | The balance of credits deducted for processing the API request. |

### Notes

- Requests cannot be empty; you must provide either a text query `q` or at least one structured filter (such as `naf_codes`, `departments`, or `labels`).
- Pagination is controlled using `page` (1-based) and `per_page` (1 to 25 items), with a hard query depth limit where `page * per_page` cannot exceed 10,000.
- Executive birth date filters require the `YYYY-MM` format (for example, `1966-10`).
- Extracted SIREN numbers from query results can be passed directly to [recherche-entreprises/get-company](/apis/recherche-entreprises/get-company) for detailed administrative histories.
- Data comes from French Company Search and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/recherche-entreprises/search-companies.json`](../../../catalog/models/recherche-entreprises/search-companies.json) · Store page: https://www.sandbase.ai/model/recherche-entreprises/search-companies
