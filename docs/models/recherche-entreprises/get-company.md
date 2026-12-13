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

This API retrieves detailed official records for a single French legal entity using its 9-digit SIREN identifier or an Annuaire des Entreprises URL. The response includes legal registration metadata, NAF activity classifications, headcount ranges, head office details, published executives, and recent financial figures. It returns an error or not-found status if the entity does not exist or has non-diffusible open data status.

### Use cases

- Verify legal status, registration dates, and registered address during vendor onboarding.
- Screen company executives, corporate officers, and appointed statutory auditors for compliance checks.
- Extract recent revenue, net income, and headcount bands for M&A target evaluations.
- Validate VAT numbers and establishment counts for French business partners.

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

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | Array containing the execution results and response status for the requested company lookup. |
| `alexandria[].alexandriaId` | Unique internal tracking identifier for the processed request execution. |
| `alexandria[].capability` | The specific operation invoked, such as companies/get_company. |
| `alexandria[].error.code` | Machine-readable error classification string indicating why a request failed. |
| `alexandria[].error.message` | Human-readable explanation describing the error condition or missing parameters. |
| `alexandria[].error.status` | Standard HTTP error status code represented as an integer. |
| `alexandria[].provider` | Identifier of the service provider fulfilling the request. |
| `alexandria[].workflowRunId` | Unique UUID assigned to track the execution workflow. |

### Notes

- You must provide either a 9-digit `siren` (validated against the Luhn algorithm, spaces allowed) or a valid Annuaire des Entreprises `url`.
- When you only possess a company name rather than an identifier, look up the SIREN first using [recherche-entreprises/search-companies](/apis/recherche-entreprises/search-companies).
- Returns an error status if the company record is marked as non-diffusible or not found in the national registry.
- Data comes from French Company Search and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/recherche-entreprises/get-company.json`](../../../catalog/models/recherche-entreprises/get-company.json) · Store page: https://www.sandbase.ai/model/recherche-entreprises/get-company
