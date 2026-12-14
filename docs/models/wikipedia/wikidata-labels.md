# Wikipedia Wikidata Labels API: pricing, parameters and code examples

`wikipedia/wikidata-labels` · data API · Wikipedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.002 per call · **Modes:** sync

Get the name of a Wikidata item or property in every language, keyed by language code.

## Pricing

- **$0.002 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wikipedia/wikidata-labels", "identifier": "Q42"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wikipedia/wikidata-labels', {'identifier': 'Q42'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("wikipedia/wikidata-labels", {
  "identifier": "Q42"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "wikipedia/wikidata-labels", sandbase.Params{
	"identifier": "Q42",
})
```

Same call via the path form: `POST /v1/api/wikipedia/wikidata-labels` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `fields` | array |  | Return only these fields, in dot notation, for example `entity.labels.en` or `entity.statements.P569`. Omit for the full record.  |
| `identifier` | string | yes | Wikidata item or property ID, for example `Q42` or `P31`.  |

## Details

One object mapping Wikimedia language code to the label in that language, for example { en: "Douglas Adams", fr: "Douglas Adams" }.

### When to use

Get the name of a Wikidata item or property in every language, keyed by language code. Cheaper than wikidata/item when only names are needed, for example to label the property and value IDs in a statement. Beta upstream.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wikipedia/wikidata-labels" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"identifier": "Q42"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `identifier` | string | Yes | Wikidata item or property ID, for example `Q42` or `P31`. |
| `fields` | array<string> | No | Return only these fields, in dot notation, for example `entity.labels.en` or `entity.statements.P569`. Omit for the full record. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "en": "<en>"
}
```

### Notes

- Data comes from Wikipedia and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wikipedia/wikidata-labels.json`](../../../catalog/models/wikipedia/wikidata-labels.json) · Store page: https://www.sandbase.ai/model/wikipedia/wikidata-labels
