# Companies House Persons With Significant Control API: pricing, parameters and code examples

`companies-house/persons-with-significant-control` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read public PSC records, statements or explicit exemption information for a company.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/persons-with-significant-control", "company_number": "00445790"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('companies-house/persons-with-significant-control', {'company_number': '00445790'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("companies-house/persons-with-significant-control", {
  "company_number": "00445790"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "companies-house/persons-with-significant-control", sandbase.Params{
	"company_number": "00445790",
})
```

Same call via the path form: `POST /v1/api/companies-house/persons-with-significant-control` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `company_number` | string | yes | Eight-character company number, retaining prefixes and leading zeros. Pattern: ^[A-Z0-9]{8}$.  |

## Details

The Companies House Persons With Significant Control API retrieves beneficial ownership records, statutory PSC statements, and formal exemption details for a UK entity. It requires an eight-character company number, including any leading zeros or uppercase prefixes.

### Use cases

- Verify the beneficial ownership or controlling interests of a UK-registered company.
- Check whether a public company is exempt from PSC filing requirements due to trading on a regulated market.
- Inspect statutory PSC statements filed in lieu of individual owner disclosures.
- Automate corporate compliance audits and anti-money laundering (AML) ownership checks.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/companies-house/persons-with-significant-control" \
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
  "company_name": "TESCO PLC",
  "company_number": "00445790",
  "exemption_reason": "The PSC information is not available because:",
  "exemptions": [
    "From 18 June 2018 the company is exempt from the requirement to obtain information of its PSC because it has voting shares admitted to trading on a UK regula..."
  ],
  "observed_at_ms": 1797128933288,
  "pagination": {
    "end_reason": "no_next_link",
    "limited_by_source": false,
    "next_cursor": null,
    "next_page": null,
    "next_url": null,
    "page": 1,
    "previous_cursor": null,
    "previous_page": null,
    "previous_url": null,
    "source_result_limit": null,
    "total_reported": null
  },
  "records": [],
  "returned": 0,
  "source_url": "https://find-and-update.company-information.service.gov.uk/company/00445790/persons-with-significant-control",
  "state": "exempt",
  "statements": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `company_name` | The official registered name of the company. |
| `company_number` | The eight-character registration identifier for the company. |
| `state` | The status of the company's PSC disclosures, such as "exempt". |
| `exemption_reason` | The contextual explanation for why PSC information is not provided. |
| `exemptions[]` | A string describing the specific statutory exemption rule and its effective date. |
| `observed_at_ms` | The timestamp indicating when the record was observed, expressed in Unix milliseconds. |
| `pagination.page` | The current page number within the paginated result set. |
| `source_url` | The direct web URL to the company's PSC page on the Companies House service. |

### Notes

- The `company_number` parameter must be exactly eight alphanumeric characters matching the pattern `^[A-Z0-9]{8}$`, preserving any leading zeros.
- When a company is exempt from PSC reporting (such as listed public companies), `state` is set to "exempt" and the `records` list will be empty.
- Pagination details are provided in the `pagination` object, with `pagination.end_reason` indicating when no further pages exist.
- To quickly check PSC status without retrieving full exemption or owner lists, query [companies-house/psc-status](/apis/companies-house/psc-status).
- Data comes from Companies House and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/persons-with-significant-control.json`](../../../catalog/models/companies-house/persons-with-significant-control.json) · Store page: https://www.sandbase.ai/model/companies-house/persons-with-significant-control
