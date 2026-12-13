# Reclame Aqui Company Complaints API: pricing, parameters and code examples

`reclame-aqui/company-complaints` · data API · Reclame Aqui · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

List or paginate a company's complaints.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "reclame-aqui/company-complaints"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('reclame-aqui/company-complaints', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("reclame-aqui/company-complaints", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "reclame-aqui/company-complaints", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/reclame-aqui/company-complaints` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page number.  |
| `status` | string |  | Site tab: all (ultimas), unanswered (nao respondidas), answered (respondidas), evaluated (avaliadas), solved (resolvidas), unsolved (nao resolvidas).  |
| `category` | string |  | Category id from facets.categories. Pattern: ^-?[0-9]{1,16}$.  |
| `page_size` | number |  | Logical page size. Requests larger than ten are assembled from upstream batches of at most ten, preserving the page offset.  |
| `shortname` | string |  | Profile slug; resolved to its current company id with one extra request.  |
| `company_id` | string |  | Numeric or opaque company id from company.id or search_companies.companies[].id. Either company_id or shortname is required; do not substitute legacy_id. Pattern: ^[A-Za-z0-9_-]{1,64}$.  |
| `created_to` | string |  | Inclusive upper bound on complaint created time. YYYY-MM-DD is the end of that day. Same 255-row window as created_from. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}(T[0-9]{2}:[0-9]{2}:[0-9]{2}(\.[0-9]{1,9})?)?$.  |
| `created_from` | string |  | Inclusive lower bound on complaint created time. YYYY-MM-DD is the start of that day (the stamps are the site's local time, no offset). Applied to the rows returned. companyComplains still only serves the newest 255…  |
| `problem_type` | string |  | Problem type id from facets.problems. Pattern: ^-?[0-9]{1,16}$.  |
| `product_type` | string |  | Product type id from facets.products. Pattern: ^-?[0-9]{1,16}$.  |

## Details

Returns a paginated list of public complaints filed against a company on Reclame Aqui, ordered newest first. It supports status tab filters (such as unanswered, answered, and solved) as well as category, product, and problem facets. Requests require either a numeric company ID or the company profile shortname.

### Use cases

- Audit recent consumer complaints and monitor response statuses for a specific company profile.
- Track unresolved or unanswered complaints to prioritize customer support escalations.
- Categorize customer service issues by filtering against company-specific problem and product types.
- Gather consumer feedback scores and resolution flags to benchmark brand reputation.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/reclame-aqui/company-complaints" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Category id from facets.categories. Pattern: ^-?[0-9]{1,16}$. |
| `company_id` | string | No | Numeric or opaque company id from company.id or search_companies.companies[].id. Either company_id or shortname is required; do not substitute legacy_id. Pattern: ^[A-Za-z0-9_-]{1,64}$. |
| `created_from` | string | No | Inclusive lower bound on complaint created time. YYYY-MM-DD is the start of that day (the stamps are the site's local time, no offset). Applied to the rows returned. companyComplains still only serves the newest 255 complaints, so this does not reach older history. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}(T[0-9]{2}:[0-9]{2}:[0-9]{2}(\.[0-9]{1,9})?)?$. |
| `created_to` | string | No | Inclusive upper bound on complaint created time. YYYY-MM-DD is the end of that day. Same 255-row window as created_from. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}(T[0-9]{2}:[0-9]{2}:[0-9]{2}(\.[0-9]{1,9})?)?$. |
| `page` | number | No | 1-based page number. |
| `page_size` | number | No | Logical page size. Requests larger than ten are assembled from upstream batches of at most ten, preserving the page offset. |
| `problem_type` | string | No | Problem type id from facets.problems. Pattern: ^-?[0-9]{1,16}$. |
| `product_type` | string | No | Product type id from facets.products. Pattern: ^-?[0-9]{1,16}$. |
| `shortname` | string | No | Profile slug; resolved to its current company id with one extra request. |
| `status` | string | No | Site tab: all (ultimas), unanswered (nao respondidas), answered (respondidas), evaluated (avaliadas), solved (resolvidas), unsolved (nao resolvidas). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "4cada34d4a6d67883bc27533444225a1940174a72c158c5bf6601e0fc1d24a37",
      "capability": "complaints/company_complaints",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: one of `company_id` or `shortname` is required",
        "status": 400
      },
      "feedbackRef": "aIX6t84CLsB",
      "feedbackToken": "v1.WyI0Y2FkYTM0ZDRhNmQ2Nzg4M2JjMjc1MzM0NDQyMjVhMTk0MDE3NGE3MmMxNThjNWJmNjYwMWUwZmMxZDI0YTM3IiwicmVjbGFtZWFxdWktY29tLWJyIiwiY29tcGxhaW50cy9jb21wYW55X2NvbXBsYW...",
      "provider": "reclameaqui-com-br",
      "providerRequestId": "a1f3923d-b07b-4005-b8b1-aa7d92af56ae",
      "workflowRunId": "a1f3923d-b07b-4005-b8b1-aa7d92af56ae"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | Array of execution results and diagnostic metadata returned for the request. |
| `alexandria[].alexandriaId` | Unique internal identifier for the platform operation. |
| `alexandria[].capability` | Name of the capability executed, such as complaints/company_complaints. |
| `alexandria[].error.code` | Machine-readable error string indicating the reason for failure. |
| `alexandria[].error.message` | Human-readable description of why the request failed or was rejected. |
| `alexandria[].error.status` | HTTP status code representing the error state, such as 400. |
| `alexandria[].feedbackRef` | Reference token used for feedback and tracking upstream responses. |
| `alexandria[].provider` | Origin platform identifier, reclameaqui-com-br. |
| `alexandria[].workflowRunId` | UUID identifying the specific workflow execution run. |

### Notes

- Either `company_id` (discoverable via [reclame-aqui/search-companies](/apis/reclame-aqui/search-companies) or [reclame-aqui/company](/apis/reclame-aqui/company)) or `shortname` must be provided in the request body.
- The upstream complaint service only exposes the newest 255 complaints; setting an offset beyond 255 returns an upstream window warning rather than additional older complaints.
- Date filters `created_from` and `created_to` accept `YYYY-MM-DD` or `YYYY-MM-DDTHH:MM:SS` formats and filter within the available 255-complaint window without extending into older history.
- Paginate using the 1-based `page` parameter alongside `page_size`, continuing as long as `next_page` is present in the response.
- Data comes from Reclame Aqui and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/reclame-aqui/company-complaints.json`](../../../catalog/models/reclame-aqui/company-complaints.json) · Store page: https://www.sandbase.ai/model/reclame-aqui/company-complaints
