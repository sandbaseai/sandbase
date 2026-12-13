# Reclame Aqui Complaint API: pricing, parameters and code examples

`reclame-aqui/complaint` · data API · Reclame Aqui · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Read one complaint's text, the company reply and the consumer's evaluation.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "reclame-aqui/complaint"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('reclame-aqui/complaint', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("reclame-aqui/complaint", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "reclame-aqui/complaint", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/reclame-aqui/complaint` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Complaint page URL https://www.reclameaqui.com.br/<company-shortname>/<slug>_<complaintId>/. Either url, or company_shortname and complaint_id, is required.  |
| `complaint_id` | string |  | 16-character complaint id (the suffix after the last underscore in the page URL). Pattern: ^[A-Za-z0-9_-]{16}$.  |
| `company_shortname` | string |  | Company shortname.  |

## Details

One public complaint by page URL or by company shortname plus complaint id (SSR complaint page, ComplaintReadingClient island props): title, full public text, status, solved/evaluated flags, consumer score and 'would deal again' answer, location, problem/product/category, every public interaction (company ANSWER, consumer FINAL_ANSWER and others) with its text and date, and a company summary with its current reputation. Unknown ids are not_found.

### When to use

Read one complaint's text, the company reply and the consumer's evaluation. Ids and URLs come from company_complaints or search_complaints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/reclame-aqui/complaint" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_shortname` | string | No | Company shortname. |
| `complaint_id` | string | No | 16-character complaint id (the suffix after the last underscore in the page URL). Pattern: ^[A-Za-z0-9_-]{16}$. |
| `url` | string | No | Complaint page URL https://www.reclameaqui.com.br/<company-shortname>/<slug>_<complaintId>/. Either url, or company_shortname and complaint_id, is required. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "1ce61e0f1b35f36c40172f2c33c3ebb4fd577834c38403c57a6b504eeb594e56",
      "capability": "complaints/complaint",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: give `url`, or both `company_shortname` and `complaint_id`",
        "status": 400
      },
      "feedbackRef": "a28C8rSeVsl",
      "feedbackToken": "v1.WyIxY2U2MWUwZjFiMzVmMzZjNDAxNzJmMmMzM2MzZWJiNGZkNTc3ODM0YzM4NDAzYzU3YTZiNTA0ZWViNTk0ZTU2IiwicmVjbGFtZWFxdWktY29tLWJyIiwiY29tcGxhaW50cy9jb21wbGFpbnQiLDE3OT...",
      "provider": "reclameaqui-com-br",
      "providerRequestId": "d135d9e8-fdd6-4d00-808d-0101f146380d",
      "workflowRunId": "d135d9e8-fdd6-4d00-808d-0101f146380d"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Reclame Aqui through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/reclame-aqui/complaint.json`](../../../catalog/models/reclame-aqui/complaint.json) · Store page: https://www.sandbase.ai/model/reclame-aqui/complaint
