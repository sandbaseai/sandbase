# Companies House Company API: pricing, parameters and code examples

`companies-house/company` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read a company overview, deadlines, SICs, former names and available sections.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API retrieves a comprehensive overview profile for a UK company using its official registration number. The response returns details including company status, incorporation date, registered address, filing deadlines, SIC codes, and previous names. It requires an eight-character company number with leading zeros and alphabetical prefixes preserved.

### Use cases

- Verify the active legal status and registered address of a UK business during customer onboarding.
- Track upcoming statutory filing deadlines for annual accounts and confirmation statements.
- Audit a business's historical legal name changes and associated operational periods.
- Identify a company's primary business activities using standardized Standard Industrial Classification (SIC) codes.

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

### Response fields

| Field | Meaning |
|---|---|
| `company_number` | The unique eight-character identifier assigned to the company by Companies House. |
| `status` | The current operational standing of the company, such as 'Active'. |
| `accounts.due_by` | The deadline date by which the company's next set of statutory accounts must be submitted. |
| `confirmation_statement.next_date` | The date when the next annual confirmation statement period ends. |
| `address.value` | The full formatted string representing the company's official registered office address. |
| `previous_names[].name` | A former legal name under which the company was previously registered. |
| `previous_names[].period` | The date span during which the company operated under the former name. |
| `sic_codes[].code` | The numeric Standard Industrial Classification (SIC) code indicating the company's trade activity. |
| `observed_at_ms` | The Unix timestamp in milliseconds indicating when the company profile data was captured. |

### Notes

- The company_number parameter requires an exact eight-character string matching the regex pattern ^[A-Z0-9]{8}$, meaning leading zeros and regional prefixes must not be stripped.
- To discover valid registration numbers prior to lookup, use [companies-house/search](/apis/companies-house/search) or [companies-house/advanced-search](/apis/companies-house/advanced-search).
- Dates across sections such as accounts and confirmation_statement are returned as formatted human-readable strings (e.g., '26 August 2027').
- Data comes from Companies House and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/company.json`](../../../catalog/models/companies-house/company.json) · Store page: https://www.sandbase.ai/model/companies-house/company
