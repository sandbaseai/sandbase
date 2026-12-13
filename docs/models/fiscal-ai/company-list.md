# Fiscal.ai Company List API: pricing, parameters and code examples

`fiscal-ai/company-list` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.001 per call · **Modes:** sync

Call to discover what is covered, or to resolve names to identifiers when you do not already have a ticker.

## Pricing

- **$0.001 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/company-list"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/company-list', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/company-list", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/company-list", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/company-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `compact` | boolean |  | Return a slimmer row: fewer descriptors per company, for when the list is only being used to resolve identifiers.  |
| `pageNumber` | number |  | Page number, 1-indexed.  |

## Details

One company per row. Free-plan keys receive a single page of free-plan companies. Paginated: the body also carries a `pagination` block with page, pageSize, totalCount, totalPages, hasNextPage and hasPreviousPage.

### When to use

Call to discover what is covered, or to resolve names to identifiers when you do not already have a ticker. Check the per-company dataset list before assuming a costlier capability will answer for it.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/company-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `pageNumber` | number | No | Page number, 1-indexed. |
| `compact` | boolean | No | Return a slimmer row: fewer descriptors per company, for when the list is only being used to resolve identifiers. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "companyFiscalIdentifier": "<companyFiscalIdentifier>",
      "companyKey": "<companyKey>",
      "displayNameEnglish": "<displayNameEnglish>",
      "legalNameEnglish": "<legalNameEnglish>",
      "tradeNameEnglish": "<tradeNameEnglish>",
      "legalNameNative": {},
      "tradeNameNative": {},
      "companyType": "<companyType>",
      "companyStatus": "<companyStatus>",
      "headquartersCountryCode": "<headquartersCountryCode>",
      "headquartersCountryName": "<headquartersCountryName>",
      "headquartersRegion": "<headquartersRegion>",
      "legalDomicileCountryCode": "<legalDomicileCountryCode>",
      "legalDomicileCountryName": "<legalDomicileCountryName>",
      "sector": "<sector>",
      "industryGroup": "<industryGroup>",
      "industry": "<industry>",
      "subIndustry": "<subIndustry>",
      "reportingTemplate": "<reportingTemplate>",
      "cik": "<cik>",
      "marketCapUsd": 0,
      "primaryListing": {},
      "companyId": 0,
      "reportingCurrency": "<reportingCurrency>",
      "updatedAt": 0,
      "earningsFilingDate": "<earningsFilingDate>",
      "availableDatasets": []
    }
  ]
}
```

### Notes

- Data comes from Fiscal.ai through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/company-list.json`](../../../catalog/models/fiscal-ai/company-list.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/company-list
