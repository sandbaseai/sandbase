# Companies House Company API: pricing, parameters and code examples

`companies-house/company` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Read a company overview, deadlines, SICs, former names and available sections.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/company", "company_number": "00445790"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('companies-house/company', {'company_number': '00445790'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("companies-house/company", {
  "company_number": "00445790"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "companies-house/company", sandbase.Params{
	"company_number": "00445790",
})
```

Same call via the path form: `POST /v1/api/companies-house/company` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `company_number` | string | yes | Eight-character company number, retaining prefixes and leading zeros. Pattern: ^[A-Z0-9]{8}$.  |

## Details

Read a company overview, deadlines, SICs, former names and available sections. Preserve different date/address meanings and partial profiles for special company types.

### When to use

Read a company overview, deadlines, SICs, former names and available sections. Preserve different date/address meanings and partial profiles for special company types.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/companies-house/company" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_number": "00445790"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_number` | string | Yes | Eight-character company number, retaining prefixes and leading zeros. Pattern: ^[A-Z0-9]{8}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "accounts": {
    "due_by": "26 August 2027",
    "last_date": "28 February 2026",
    "next_date": "26 February 2027"
  },
  "address": {
    "label": "Registered office address",
    "value": "Tesco House, Shire Park, Kestrel Way, Welwyn Garden City, United Kingdom, AL7 1GA"
  },
  "company_number": "00445790",
  "company_type": "Public limited Company",
  "confirmation_statement": {
    "due_by": "2 July 2027",
    "last_date": "18 June 2026",
    "next_date": "18 June 2027"
  },
  "creation_date": {
    "label": "Incorporated on",
    "value": "27 November 1947"
  },
  "fields": [
    {
      "label": "Registered office address",
      "value": "Tesco House, Shire Park, Kestrel Way, Welwyn Garden City, United Kingdom, AL7 1GA"
    }
  ],
  "incorporated_on": "27 November 1947",
  "name": "TESCO PLC",
  "observed_at_ms": 1797128928398,
  "previous_names": [
    {
      "name": "TESCO STORES (HOLDINGS) PUBLIC LIMITED COMPANY",
      "period": "14 Dec 1981 - 25 Aug 1983"
    }
  ],
  "referral_url": null,
  "sections": [
    {
      "heading": "Accounts",
      "text": "Accounts Next accounts made up to 26 February 2027 due by 26 August 2027 Last accounts made up to 28 February 2026"
    }
  ],
  "sic_codes": [
    {
      "code": "47110",
      "description": "Retail sale in non-specialised stores with food, beverages or tobacco predominating"
    }
  ],
  "source_url": "https://find-and-update.company-information.service.gov.uk/company/00445790",
  "state": "found",
  "status": "Active",
  "tabs": [
    {
      "label": "Overview",
      "url": "https://find-and-update.company-information.service.gov.uk/company/00445790"
    }
  ]
}
```

### Notes

- Data comes from Companies House through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/company.json`](../../../catalog/models/companies-house/company.json) · Store page: https://www.sandbase.ai/model/companies-house/company
