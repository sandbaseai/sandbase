# Reclame Aqui Company API: pricing, parameters and code examples

`reclame-aqui/company` · data API · Reclame Aqui · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Look up a company's reputation and identity when you know its shortname (from search_companies or a pasted profile URL).

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "reclame-aqui/company"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('reclame-aqui/company', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("reclame-aqui/company", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "reclame-aqui/company", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/reclame-aqui/company` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Profile URL such as https://www.reclameaqui.com.br/empresa/magazine-luiza-loja-online/ (any sub-path of the profile is accepted).  |
| `shortname` | string |  | Profile slug, e.g. magazine-luiza-loja-online. Either shortname or url is required.  |

## Details

The Reclame Aqui Company API returns a company's complete profile and reputation data, including legal identity details, contact information, industry segments, and reputation metrics across multiple time windows. Requests require either the company's profile slug or a direct profile URL. If an unknown shortname is queried, the endpoint returns a not-found status.

### Use cases

- Verify Brazilian business credentials including official company name, fantasy name, and CNPJ.
- Evaluate customer service performance using response rates, solution rates, and the 6-month reputation score.
- Extract verified customer service contact details such as official phone numbers and support URLs.
- Track historical customer satisfaction trends across different published evaluation periods.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/reclame-aqui/company" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shortname` | string | No | Profile slug, e.g. magazine-luiza-loja-online. Either shortname or url is required. |
| `url` | string | No | Profile URL such as https://www.reclameaqui.com.br/empresa/magazine-luiza-loja-online/ (any sub-path of the profile is accepted). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "e16c8278a0b7a6ed94d4f1e35bcbaf0b4b7a280b2d5968044d990ac6a34f4225",
      "capability": "complaints/company",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: one of `shortname` or `url` is required",
        "status": 400
      },
      "feedbackRef": "a4w8aYKaYd1",
      "feedbackToken": "v1.WyJlMTZjODI3OGEwYjdhNmVkOTRkNGYxZTM1YmNiYWYwYjRiN2EyODBiMmQ1OTY4MDQ0ZDk5MGFjNmEzNGY0MjI1IiwicmVjbGFtZWFxdWktY29tLWJyIiwiY29tcGxhaW50cy9jb21wYW55IiwxNzk3MT...",
      "provider": "reclameaqui-com-br",
      "providerRequestId": "a34684b5-ea6d-42dc-9db9-4a3214041562",
      "workflowRunId": "a34684b5-ea6d-42dc-9db9-4a3214041562"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | An array containing execution status objects and response payloads for the request. |
| `alexandria[].alexandriaId` | The unique internal execution identifier string generated for the run. |
| `alexandria[].capability` | The specific platform capability invoked, in this case complaints/company. |
| `alexandria[].error.code` | The machine-readable error string, such as invalid_option when inputs are missing. |
| `alexandria[].error.message` | A plain English description explaining the cause of the failure. |
| `alexandria[].error.status` | The HTTP-style status code for the error, such as 400 for bad requests. |
| `alexandria[].feedbackToken` | A signed token string used to report feedback on this specific query execution. |
| `alexandria[].providerRequestId` | The unique request UUID assigned to track the execution with the provider. |

### Notes

- At least one of shortname (e.g., magazine-luiza-loja-online) or url (a full Reclame Aqui company URL) must be provided in the request body.
- If you do not know a company's slug, look it up by name first using [reclame-aqui/search-companies](/apis/reclame-aqui/search-companies).
- To retrieve user reviews and support tickets for a discovered company, pass the shortname to [reclame-aqui/company-complaints](/apis/reclame-aqui/company-complaints).
- Data comes from Reclame Aqui and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/reclame-aqui/company.json`](../../../catalog/models/reclame-aqui/company.json) · Store page: https://www.sandbase.ai/model/reclame-aqui/company
