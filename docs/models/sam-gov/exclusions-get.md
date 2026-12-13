# SAM.gov Exclusions Get API: pricing, parameters and code examples

`sam-gov/exclusions-get` · data API · SAM.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Look up one exclusion record, or check whether a registrant is excluded.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sam-gov/exclusions-get"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sam-gov/exclusions-get', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sam-gov/exclusions-get", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sam-gov/exclusions-get", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sam-gov/exclusions-get` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `uei_sam` | string |  | Pattern: ^[A-Za-z0-9]{12}$.  |
| `cage_code` | string |  | Pattern: ^[A-Za-z0-9]{5}$.  |
| `sam_number` | string |  | Exclusion SAM Number (UUID). Pattern: ^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$.  |

## Details

One exclusion by SAM Number (the UUID in the extract's `SAM Number` column, served by SAM.gov's view-exclusion-details service), or every exclusion of a UEI or CAGE code (the v4 exclusions API, with the SAM Number resolved through the UI exclusion index). Same record shape as exclusions_list; the `source` field says which service answered.

### When to use

Look up one exclusion record, or check whether a registrant is excluded.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sam-gov/exclusions-get" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cage_code` | string | No | Pattern: ^[A-Za-z0-9]{5}$. |
| `sam_number` | string | No | Exclusion SAM Number (UUID). Pattern: ^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$. |
| `uei_sam` | string | No | Pattern: ^[A-Za-z0-9]{12}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "157c628f371714d4aaaf9fb80950ec4ba894af56b27a9e01ee1a2621e9edb42c",
      "capability": "opportunities/exclusions_get",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: give exactly one of sam_number, uei_sam or cage_code",
        "status": 400
      },
      "feedbackRef": "aOr0seTrJv9",
      "feedbackToken": "v1.WyIxNTdjNjI4ZjM3MTcxNGQ0YWFhZjlmYjgwOTUwZWM0YmE4OTRhZjU2YjI3YTllMDFlZTFhMjYyMWU5ZWRiNDJjIiwic2FtLWdvdiIsIm9wcG9ydHVuaXRpZXMvZXhjbHVzaW9uc19nZXQiLDE3OTcxNT...",
      "provider": "sam-gov",
      "providerRequestId": "dfb79fbc-7449-4fdf-ba30-f116672b4fa3",
      "workflowRunId": "dfb79fbc-7449-4fdf-ba30-f116672b4fa3"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from SAM.gov through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sam-gov/exclusions-get.json`](../../../catalog/models/sam-gov/exclusions-get.json) · Store page: https://www.sandbase.ai/model/sam-gov/exclusions-get
