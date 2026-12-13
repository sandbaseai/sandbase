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

One company's reputation profile by shortname or profile URL (iosite company/shortname): identity (name, fantasy name, CNPJ, status), description, website, contact URL, phones, address, segments, the headline 6-month reputation index (score, status, totals, response/solution/deal-again rates) and every published reputation window. Unknown shortnames are not_found.

### When to use

Look up a company's reputation and identity when you know its shortname (from search_companies or a pasted profile URL).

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

### Notes

- Data comes from Reclame Aqui through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/reclame-aqui/company.json`](../../../catalog/models/reclame-aqui/company.json) · Store page: https://www.sandbase.ai/model/reclame-aqui/company
