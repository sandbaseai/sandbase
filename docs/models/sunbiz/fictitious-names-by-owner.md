# Florida Sunbiz Fictitious Names by Owner API: pricing, parameters and code examples

`sunbiz/fictitious-names-by-owner` · data API · Florida Sunbiz · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Reverse lookup: from a Florida entity (document number or FEI/EIN) to the trade names it operates under.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sunbiz/fictitious-names-by-owner"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sunbiz/fictitious-names-by-owner', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sunbiz/fictitious-names-by-owner", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sunbiz/fictitious-names-by-owner", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sunbiz/fictitious-names-by-owner` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | Unmodified next_cursor from a preceding response, when the source split the list.  |
| `fei_ein` | string |  | Owner's FEI/EIN, 9 digits with or without the hyphen. Pattern: ^[0-9]{2}-?[0-9]{7}$.  |
| `document_number` | string |  | Owner's Florida entity document number, e.g. P18000024094. Pattern: ^[A-Za-z0-9]{1,12}$.  |

## Details

List every Florida fictitious name (DBA) registered to an owner, by the owner's Florida entity document number (from search/entity) or by the owner's FEI/EIN. Exactly one identifier. Fails with not_found when the registry lists no fictitious names for it (the source does not distinguish an unknown identifier from an owner without DBAs).

### When to use

Reverse lookup: from a Florida entity (document number or FEI/EIN) to the trade names it operates under.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sunbiz/fictitious-names-by-owner" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | Unmodified next_cursor from a preceding response, when the source split the list. |
| `document_number` | string | No | Owner's Florida entity document number, e.g. P18000024094. Pattern: ^[A-Za-z0-9]{1,12}$. |
| `fei_ein` | string | No | Owner's FEI/EIN, 9 digits with or without the hyphen. Pattern: ^[0-9]{2}-?[0-9]{7}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "a69dacea93a00dc5ca557f9c5c7621076608a267337ea307c007fef9caef22b7",
      "capability": "entities/fictitious_names_by_owner",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: Supply exactly one of document_number or fei_ein",
        "status": 400
      },
      "feedbackRef": "aug08Ipb9-K",
      "feedbackToken": "v1.WyJhNjlkYWNlYTkzYTAwZGM1Y2E1NTdmOWM1Yzc2MjEwNzY2MDhhMjY3MzM3ZWEzMDdjMDA3ZmVmOWNhZWYyMmI3Iiwic2VhcmNoLXN1bmJpei1vcmciLCJlbnRpdGllcy9maWN0aXRpb3VzX25hbWVzX2...",
      "provider": "search-sunbiz-org",
      "providerRequestId": "381b9cac-ad70-4ede-9719-35e1bb1c9d51",
      "workflowRunId": "381b9cac-ad70-4ede-9719-35e1bb1c9d51"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Florida Sunbiz through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sunbiz/fictitious-names-by-owner.json`](../../../catalog/models/sunbiz/fictitious-names-by-owner.json) · Store page: https://www.sandbase.ai/model/sunbiz/fictitious-names-by-owner
