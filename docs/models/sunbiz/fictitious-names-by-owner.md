# Florida Sunbiz Fictitious Names by Owner API: pricing, parameters and code examples

`sunbiz/fictitious-names-by-owner` · data API · Florida Sunbiz · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Reverse lookup: from a Florida entity (document number or FEI/EIN) to the trade names it operates under.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "list_title": "Fictitious Name Owner Document Number List",
  "next_cursor": null,
  "observed_at_ms": 1792257025616,
  "owner_document_number": "P18000024094",
  "owner_fei_ein": null,
  "previous_cursor": null,
  "records": [
    {
      "address": "174 GLADES ROAD",
      "city": "BOCA RATON",
      "county": "PALM BEACH",
      "name": "BOCA SIGNWORKS",
      "registration_number": "G18000051189",
      "source_url": "https://dos.sunbiz.org/scripts/ficidet.exe?action=DETCHR&docnum=G18000051189&chrnum=P18000024094&seq=000000001&rdocnum=G18000051189&rchrnum=P18000024094&rseq...",
      "state": "FL",
      "status": "E"
    }
  ],
  "scope": "Every fictitious name the Florida registry links to this owner identifier, as listed by the source; status letters are the source's (A active, E expired obse...",
  "source_url": "https://dos.sunbiz.org/scripts/ficchrl.exe"
}
```

### Notes

- Data comes from Florida Sunbiz and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sunbiz/fictitious-names-by-owner.json`](../../../catalog/models/sunbiz/fictitious-names-by-owner.json) · Store page: https://www.sandbase.ai/model/sunbiz/fictitious-names-by-owner
