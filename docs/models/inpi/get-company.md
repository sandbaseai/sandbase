# INPI Get Company API: pricing, parameters and code examples

`inpi/get-company` · data API · INPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

When the 9-digit SIREN is known (from search_companies or a trademark holder's identifier).

## Pricing

- **$0.01 per call** (USD)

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

One RNE company record by SIREN: name, legal form, APE code, registration and activity start dates, deregistration flag, registered address, head-office SIRET, main activity, corporate purpose and share capital.

### When to use

When the 9-digit SIREN is known (from search_companies or a trademark holder's identifier).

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

### Notes

- Data comes from INPI through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/inpi/get-company.json`](../../../catalog/models/inpi/get-company.json) · Store page: https://www.sandbase.ai/model/inpi/get-company
