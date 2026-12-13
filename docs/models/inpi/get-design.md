# INPI Get Design API: pricing, parameters and code examples

`inpi/get-design` · data API · INPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

When a design id from search_designs is known.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "inpi/get-design", "id": "FR20242952-032"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('inpi/get-design', {'id': 'FR20242952-032'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("inpi/get-design", {
  "id": "FR20242952-032"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "inpi/get-design", sandbase.Params{
	"id": "FR20242952-032",
})
```

Same call via the path form: `POST /v1/api/inpi/get-design` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | FR{application number}-{design index} or WODM/{number}-{index}.  |

## Details

One design record by site identifier (FR20242952-032 or WODM/095896-002): title, status, dates, publication, Locarno classes, applicants, representatives and reproductions.

### When to use

When a design id from search_designs is known.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/inpi/get-design" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "FR20242952-032"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | FR{application number}-{design index} or WODM/{number}-{index}. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "applicants": [
    {
      "city": "Paris",
      "country": "FR",
      "identifier": null,
      "name": "Audibet Marc"
    }
  ],
  "application_date": "2024-07-02",
  "application_number": "20242952",
  "design_reference": "032",
  "designs_in_application": "33",
  "expiry_date": "2029-07-02",
  "id": "FR20242952-032",
  "last_update": {
    "fr": "2026-12-04T04:49:19Z",
    "wo": "2026-12-11T04:37:22Z"
  },
  "locarno_classes": [
    "0301"
  ],
  "observed_at_ms": 1797167787865,
  "office": "FR",
  "publication_date": "2024-08-16",
  "publication_identifier": "2024-17",
  "registration_number": "20242952",
  "representatives": [
    {
      "city": "Paris",
      "country": "FR",
      "identifier": null,
      "name": "COHEN-SOLAL Lyne"
    }
  ],
  "source": "data.inpi.fr",
  "status": "Registered",
  "title": "sac",
  "url": "https://data.inpi.fr/dessins_modeles/FR20242952-032",
  "views": [
    {
      "number": "1129923",
      "title": "Reproduction 32.1 : sac noir anse obsidienne étiquette Chanel céramique synthétique."
    }
  ]
}
```

### Notes

- Data comes from INPI through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/inpi/get-design.json`](../../../catalog/models/inpi/get-design.json) · Store page: https://www.sandbase.ai/model/inpi/get-design
