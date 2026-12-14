# Wikipedia Wikidata Property API: pricing, parameters and code examples

`wikipedia/wikidata-property` · data API · Wikipedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.002 per call · **Modes:** sync

Read a Wikidata property by PID: its labels, descriptions, datatype and statements.

## Pricing

- **$0.002 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wikipedia/wikidata-property", "identifier": "P31"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wikipedia/wikidata-property', {'identifier': 'P31'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("wikipedia/wikidata-property", {
  "identifier": "P31"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "wikipedia/wikidata-property", sandbase.Params{
	"identifier": "P31",
})
```

Same call via the path form: `POST /v1/api/wikipedia/wikidata-property` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `fields` | array |  | Return only these fields, in dot notation, for example `entity.labels.en` or `entity.statements.P569`. Omit for the full record.  |
| `identifier` | string | yes | Wikidata property ID (PID), for example `P31` (instance of) or `P569` (date of birth).  |

## Details

One Wikidata property, latest revision. Entity data is CC0.

### When to use

Read a Wikidata property by PID: its labels, descriptions, datatype and statements. Use to learn what a statement key in an item, such as P569, means. Beta upstream.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wikipedia/wikidata-property" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"identifier": "P31"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `identifier` | string | Yes | Wikidata property ID (PID), for example `P31` (instance of) or `P569` (date of birth). |
| `fields` | array<string> | No | Return only these fields, in dot notation, for example `entity.labels.en` or `entity.statements.P569`. Omit for the full record. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "name": "<name>",
  "url": "<url>",
  "date_modified": "<date_modified>",
  "entity": {},
  "version": {},
  "license": []
}
```

### Notes

- Data comes from Wikipedia and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wikipedia/wikidata-property.json`](../../../catalog/models/wikipedia/wikidata-property.json) · Store page: https://www.sandbase.ai/model/wikipedia/wikidata-property
