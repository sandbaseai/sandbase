# BidNet Get Solicitation API: pricing, parameters and code examples

`bidnet/get-solicitation` · data API · BidNet Direct · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Read the detail of a solicitation found through `search_solicitations`, or of a pasted bidnetdirect.com solicitation URL.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bidnet/get-solicitation"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bidnet/get-solicitation', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bidnet/get-solicitation", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bidnet/get-solicitation", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/bidnet/get-solicitation` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string |  | Reference number (e.g. 0000411581) or notice id (e.g. 444172273888). Pattern: ^[0-9]{1,20}$.  |
| `url` | string |  | A bidnetdirect.com solicitation or notice page URL; used when `id` is absent.  |
| `kind` | string |  | Optional; inferred from the id length when absent (more than 10 digits = notice).  |

## Details

The BidNet Get Solicitation API retrieves detailed information for a specific public procurement solicitation or notice. It requires either an internal solicitation or notice reference identifier (`id`) or the direct page `url` from bidnetdirect.com. For closed solicitations, it returns complete details such as buyer contacts, dates, and requirements, while open listings return teaser information alongside a list of locked fields.

### Use cases

- Fetch complete procurement specifications, dates, and buyer contact details for closed bids identified via search.
- Parse solicitation data directly from user-supplied bidnetdirect.com URLs.
- Retrieve NIGP and NAICS category classifications associated with a specific solicitation.
- Verify whether specific solicitation fields are publicly accessible or restricted behind membership locks.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bidnet/get-solicitation" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | No | Reference number (e.g. 0000411581) or notice id (e.g. 444172273888). Pattern: ^[0-9]{1,20}$. |
| `kind` | string | No | Optional; inferred from the id length when absent (more than 10 digits = notice). |
| `url` | string | No | A bidnetdirect.com solicitation or notice page URL; used when `id` is absent. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "d3bbdb617354a4388aa369beb84a9bf767c79d3e82e309d8caadfd4affc9a532",
      "capability": "public-tenders/get_solicitation",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: id: give `id` (a reference number such as 0000411581 or a notice id such as 444172273888) or the detail page `url`",
        "status": 400
      },
      "feedbackRef": "aTe3-l30s2-",
      "feedbackToken": "v1.WyJkM2JiZGI2MTczNTRhNDM4OGFhMzY5YmViODRhOWJmNzY3Yzc5ZDNlODJlMzA5ZDhjYWFkZmQ0YWZmYzlhNTMyIiwiYmlkbmV0ZGlyZWN0LWNvbSIsInB1YmxpYy10ZW5kZXJzL2dldF9zb2xpY2l0YX...",
      "provider": "bidnetdirect-com",
      "providerRequestId": "0a42472d-2a4a-4e51-9e3f-0585b5a50c79",
      "workflowRunId": "0a42472d-2a4a-4e51-9e3f-0585b5a50c79"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | The list of execution results and response payloads for the submitted request. |
| `alexandria[].alexandriaId` | The unique hex-encoded identifier assigned to this specific execution result. |
| `alexandria[].capability` | The API operation identifier, formatted as 'public-tenders/get_solicitation'. |
| `alexandria[].error.code` | The machine-readable error string, such as 'invalid_option' when required inputs are missing. |
| `alexandria[].error.message` | A human-readable explanation describing why the request failed validation. |
| `alexandria[].error.status` | The numeric HTTP status code associated with the operation error, such as 400. |
| `alexandria[].provider` | The procurement data provider identifier, returned as 'bidnetdirect-com'. |
| `alexandria[].workflowRunId` | The unique UUID assigned to track the platform workflow execution. |

### Notes

- You must supply either `id` (a numeric string of 1 to 20 digits) or `url`; leaving both empty results in a 400 error.
- Identifiers with 10 digits represent BidNet-hosted solicitations, while 12-digit identifiers denote aggregated notices; provide `kind` to manually specify the type for other lengths.
- Solicitation identifiers and URLs can be retrieved using [bidnet/search-solicitations](/apis/bidnet/search-solicitations).
- Open listings omit member-only fields, returning them as null and enumerating them within `locked_fields`.
- Data comes from BidNet and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bidnet/get-solicitation.json`](../../../catalog/models/bidnet/get-solicitation.json) · Store page: https://www.sandbase.ai/model/bidnet/get-solicitation
