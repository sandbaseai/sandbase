# French Company Search Get Company API: pricing, parameters and code examples

`recherche-entreprises/get-company` · data API · Recherche d'entreprises · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Due diligence or M&A screening on one French company: SIREN, headcount band, revenue and executives in one call.

## Pricing

- **$0.01 per call** (USD)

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

One French legal unit by SIREN (or a pasted annuaire-entreprises.data.gouv.fr link): name, legal name, acronym, legal form with label, NAF activity with label, salaried headcount band decoded to a range, INSEE category, creation and cessation dates, status, head office (SIRET, address, postcode, commune, department, region, coordinates, activity, headcount), establishment counts, executives as published (natural persons with role, birth year/month and nationality when the source publishes them; legal entities such as auditors with their SIREN), latest published revenue and net income, VAT numbers, RNA id and public labels. not_found when the SIREN is unknown or not diffusible in open data.

### When to use

Due diligence or M&A screening on one French company: SIREN, headcount band, revenue and executives in one call. Use search_companies first when you only have a name.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/recherche-entreprises/get-company" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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
  "alexandria": [
    {
      "alexandriaId": "31e3201ff60472a39d1b708f97fa6256700d8d37896d637c29fd11cf730643fb",
      "capability": "companies/get_company",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: siren: give `siren` or `url`",
        "status": 400
      },
      "feedbackRef": "ah5vXfW9Uif",
      "feedbackToken": "v1.WyIzMWUzMjAxZmY2MDQ3MmEzOWQxYjcwOGY5N2ZhNjI1NjcwMGQ4ZDM3ODk2ZDYzN2MyOWZkMTFjZjczMDY0M2ZiIiwicmVjaGVyY2hlLWVudHJlcHJpc2VzLWFwaS1nb3V2LWZyIiwiY29tcGFuaWVzL2...",
      "provider": "recherche-entreprises-api-gouv-fr",
      "providerRequestId": "18985058-7508-4dc3-8ec8-3997d1a0208a",
      "workflowRunId": "18985058-7508-4dc3-8ec8-3997d1a0208a"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from French Company Search through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/recherche-entreprises/get-company.json`](../../../catalog/models/recherche-entreprises/get-company.json) · Store page: https://www.sandbase.ai/model/recherche-entreprises/get-company
