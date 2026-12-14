# Companies House Charges API: pricing, parameters and code examples

`companies-house/charges` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read one company-charge page, optionally outstanding charges only.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/charges", "company_number": "00445790"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('companies-house/charges', {'company_number': '00445790'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("companies-house/charges", {
  "company_number": "00445790"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "companies-house/charges", sandbase.Params{
	"company_number": "00445790",
})
```

Same call via the path form: `POST /v1/api/companies-house/charges` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | One page per call. 1000 is a tool request bound, not a guarantee of source coverage.  |
| `company_number` | string | yes | Eight-character company number, retaining prefixes and leading zeros. Pattern: ^[A-Z0-9]{8}$.  |
| `outstanding_only` | boolean |  | Outstanding only.  |

## Details

This API retrieves registered charges and mortgages filed against a UK company on Companies House. It requires an eight-character company number and supports optional parameters to filter for outstanding charges only and navigate result pages.

### Use cases

- Check whether a prospective borrower has active liens or encumbrances against its assets.
- Audit a business's historical secured debt portfolio and satisfaction timelines.
- Track security agreements executed in favor of specific pension trustees or lenders.
- Verify if a particular charge has been marked as satisfied before completing an acquisition.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/companies-house/charges" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_number": "00445790"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_number` | string | Yes | Eight-character company number, retaining prefixes and leading zeros. Pattern: ^[A-Z0-9]{8}$. |
| `outstanding_only` | boolean | No | Outstanding only. |
| `page` | number | No | One page per call. 1000 is a tool request bound, not a guarantee of source coverage. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "company_name": "TESCO PLC",
  "company_number": "00445790",
  "count_summary": "9 charges registered",
  "observed_at_ms": 1797128926768,
  "outstanding_only": false,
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
  "records": [
    {
      "amount_secured": null,
      "charge_id": "5QU1lSudRI2jTIfUv_AOVxfLxVE",
      "created_on": "4 November 2009",
      "delivered_on": "6 November 2009",
      "documents": [],
      "fields": [
        {
          "label": "Created",
          "value": "4 November 2009"
        }
      ],
      "particulars": "Right title benefit and interest in and to the account…",
      "persons_entitled": [
        "Tesco Trustee Company of Ireland Limited as Trustee of the Tesco Ireland Limited Senior Executive Pension Scheme"
      ],
      "status": "Outstanding",
      "title": "Account security agreement",
      "url": "https://find-and-update.company-information.service.gov.uk/company/00445790/charges/5QU1lSudRI2jTIfUv_AOVxfLxVE"
    }
  ],
  "returned": 9,
  "source_url": "https://find-and-update.company-information.service.gov.uk/company/00445790/charges?page=1",
  "state": "found"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `company_number` | The eight-character alphanumeric identifier of the registered company, including leading zeros. |
| `count_summary` | A text summary reporting the total count of registered charges on file. |
| `outstanding_only` | A boolean indicating whether the returned list was filtered to show only active, unsatisfied charges. |
| `pagination.page` | The current page number returned in the response. |
| `records[].charge_id` | The unique identifier string assigned to the registered charge. |
| `records[].created_on` | The creation date of the charge agreement as a formatted day, month, and year string. |
| `records[].status` | The fulfillment status of the charge, such as 'Outstanding' or 'Satisfied' with an optional date. |
| `records[].title` | The formal title or instrument type of the registered charge, such as 'Account security agreement'. |
| `records[].persons_entitled[]` | The legal names of the individuals, lenders, or corporate entities entitled to the charge. |
| `records[].particulars` | A textual description summarizing the assets, rights, or property secured by the charge. |

### Notes

- The `company_number` must be exactly eight alphanumeric characters; include standard letter prefixes and leading zeros (e.g., '00445790').
- Pagination is controlled using the `page` parameter, with `pagination.end_reason` indicating when the list has reached the end.
- To inspect full details or documentation for an individual charge ID, use [companies-house/charge](/apis/companies-house/charge), or look up broader corporate context via [companies-house/company](/apis/companies-house/company).
- Data comes from Companies House and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/charges.json`](../../../catalog/models/companies-house/charges.json) · Store page: https://www.sandbase.ai/model/companies-house/charges
