# INPI Get Company API: pricing, parameters and code examples

`inpi/get-company` · data API · INPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

When the 9-digit SIREN is known (from search_companies or a trademark holder's identifier).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "inpi/get-company", "siren": "900088022"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('inpi/get-company', {'siren': '900088022'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("inpi/get-company", {
  "siren": "900088022"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "inpi/get-company", sandbase.Params{
	"siren": "900088022",
})
```

Same call via the path form: `POST /v1/api/inpi/get-company` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `siren` | string | yes | 9-digit SIREN; spaces tolerated.  |

## Details

This API retrieves a company's registration record from the French Registre National des Entreprises (RNE). It returns entity details including legal form, registered address, activity codes, registration dates, and share capital. The request requires a single 9-digit SIREN identifier.

### Use cases

- Verifying whether a French business is actively registered or deregistered.
- Fetching the official registered office address and head-office SIRET for customer onboarding.
- Looking up the corporate purpose, APE classification code, and share capital of a commercial entity.
- Resolving company identities found in intellectual property filings from trademark or patent searches.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/inpi/get-company" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"siren": "900088022"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `siren` | string | Yes | 9-digit SIREN; spaces tolerated. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "activity_start_date": "2021-07-01",
  "address": {
    "city": "SAINTE-GENEVIEVE",
    "country": "FRANCE",
    "country_code": "FRA",
    "postal_code": "60730",
    "street": "24 T RUE DE L'EVENTAIL"
  },
  "ape_code": "6820B",
  "corporate_purpose": "Achats immobiliers pour location et revente.",
  "department": "60",
  "deregistered": false,
  "head_office_siret": "90008802200018",
  "last_update": {
    "rne": "2026-12-13T13:15:02Z"
  },
  "legal_form": "Société civile immobilière",
  "legal_form_code": "6540",
  "main_activity": "Achats immobiliers pour location et revente.",
  "name": "CHANEL",
  "observed_at_ms": 1797167788262,
  "person_type": "legal_entity",
  "registration_date": "2021-06-04",
  "share_capital": 2,
  "share_capital_currency": "EUR",
  "siren": "900088022",
  "source": "data.inpi.fr",
  "updated_at": "2026-09-26T13:25:35+02:00",
  "url": "https://data.inpi.fr/entreprises/900088022"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `siren` | The 9-digit unique French company identification number. |
| `name` | The legal name of the registered entity. |
| `head_office_siret` | The 14-digit SIRET number identifying the company's primary establishment. |
| `legal_form` | The legal organization type of the company in plain text. |
| `ape_code` | The French principal activity code (Activité Principale Exercée) assigned to the business. |
| `address.postal_code` | Five-digit French postal code for the registered office. |
| `registration_date` | The initial registration date of the entity, formatted as YYYY-MM-DD. |
| `deregistered` | Boolean flag indicating whether the company has been closed or removed from the registry. |
| `share_capital` | The total amount of declared share capital as an integer or float. |

### Notes

- The siren parameter must be a 9-digit string; spaces within the input string are tolerated.
- Dates such as registration_date and activity_start_date are formatted as ISO 8601 calendar dates (YYYY-MM-DD).
- Company identifiers obtained here can be cross-referenced with intellectual property holdings using [inpi/search-trademarks](/apis/inpi/search-trademarks) or [inpi/get-trademarks](/apis/inpi/get-trademarks).
- Data comes from INPI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/inpi/get-company.json`](../../../catalog/models/inpi/get-company.json) · Store page: https://www.sandbase.ai/model/inpi/get-company
