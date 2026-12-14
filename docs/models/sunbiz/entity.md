# Florida Sunbiz Entity API: pricing, parameters and code examples

`sunbiz/entity` · data API · Florida Sunbiz · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Look up a Florida corporate registration by document number.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sunbiz/entity", "document_number": "P01000027088"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sunbiz/entity', {'document_number': 'P01000027088'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sunbiz/entity", {
  "document_number": "P01000027088"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sunbiz/entity", sandbase.Params{
	"document_number": "P01000027088",
})
```

Same call via the path form: `POST /v1/api/sunbiz/entity` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `document_number` | string | yes | Pattern: ^[A-Z0-9]{1,12}$.  |

## Details

This API retrieves corporate registration details for a Florida entity using its official state document number. It returns the entity's legal name, filing status, FEI/EIN number, address and agent sections, and download links for historical filings. Requests require a single Florida document number as input.

### Use cases

- Verifying an entity's legal status and active standing in the state of Florida.
- Extracting registered agent details and principal office addresses for process service or due diligence.
- Retrieving direct URLs to historical annual report filings.
- Looking up the Federal Employer Identification Number (FEI/EIN) tied to a Florida business registration.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sunbiz/entity" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"document_number": "P01000027088"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `document_number` | string | Yes | Pattern: ^[A-Z0-9]{1,12}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "document_number": "P01000027088",
  "entity_type": "Florida Profit Corporation",
  "filing_information": {
    "Date Filed": "03/15/2001",
    "Document Number": "P01000027088",
    "FEI/EIN Number": "59-3703636",
    "State": "FL",
    "Status": "ACTIVE"
  },
  "filings": [
    {
      "label": "04/02/2026 -- ANNUAL REPORT",
      "url": "https://search.sunbiz.org/Inquiry/CorporationSearch/GetDocument?aggregateId=domp-p01000027088-b82e65e9-e463-45df-afd3-6d9515197b20&transactionId=p01000027088..."
    }
  ],
  "name": "PUBLIX ASSET MANAGEMENT COMPANY",
  "observed_at_ms": 1797168200031,
  "scope": "Florida registry source record. Sections retain source labels and text, including officers and registered agent when supplied. Filing links are references, n...",
  "sections": [
    {
      "heading": "Principal Address",
      "text": "Principal Address 3300 PUBLIX CORPORATE PKWY LAKELAND, FL 33811 Changed: 03/20/2023"
    }
  ],
  "source_url": "https://search.sunbiz.org/Inquiry/CorporationSearch/SearchResultDetail?inquiryType=DocumentNumber&aggregateId=domp-p01000027088-b82e65e9-e463-45df-afd3-6d951..."
}
```

### Response fields

| Field | Meaning |
|---|---|
| `document_number` | The official Florida registration document number. |
| `entity_type` | The legal structure of the business, such as 'Florida Profit Corporation'. |
| `name` | The legal registered name of the business entity. |
| `filing_information.Status` | The current corporate status with the state, such as 'ACTIVE'. |
| `filings[].label` | The label identifying the filing submission date and document type. |
| `filings[].url` | The direct URL to access the official document record or PDF. |
| `sections[].heading` | The section header identifying the block of information, such as 'Principal Address' or 'Registered Agent Name & Address'. |
| `sections[].text` | The raw text content within the section, including recorded addresses and change dates. |

### Notes

- The `document_number` parameter must be an alphanumeric string between 1 and 12 characters matching the pattern `^[A-Z0-9]{1,12}$`.
- Unsupported registration layouts or unrecognized document numbers result in an explicit error.
- If you only have a company name and need to find the document number, query [sunbiz/search](/apis/sunbiz/search) first.
- Data comes from Florida Sunbiz and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sunbiz/entity.json`](../../../catalog/models/sunbiz/entity.json) · Store page: https://www.sandbase.ai/model/sunbiz/entity
