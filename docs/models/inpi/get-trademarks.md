# INPI Get Trademarks API: pricing, parameters and code examples

`inpi/get-trademarks` · data API · INPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After search_trademarks, or when the office code + application number is known.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "inpi/get-trademarks", "ids": ["[]"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('inpi/get-trademarks', {'ids': ['[]']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("inpi/get-trademarks", {
  "ids": [
    "[]"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "inpi/get-trademarks", sandbase.Params{
	"ids": []any{"[]"},
})
```

Same call via the path form: `POST /v1/api/inpi/get-trademarks` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `ids` | array | yes | Trademark ids: office code (FR, EM, WO) followed by the application number.  |

## Details

Full trademark records for up to 20 site identifiers (FR5275249, EM019408702, WO1936936) from the JSON detail-by-id endpoint: status, dates, Nice classes with goods and services text, applicants, current holders (FR), representatives and the mark image URL.

### When to use

After search_trademarks, or when the office code + application number is known.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/inpi/get-trademarks" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ids": ["[]"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ids` | array<string> | Yes | Trademark ids: office code (FR, EM, WO) followed by the application number. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 1,
  "items": [
    {
      "applicants": [
        {
          "city": "Neuilly-sur-Seine",
          "country": "FR",
          "identifier": "542052766",
          "name": "CHANEL"
        }
      ],
      "application_date": "2025-12-30",
      "application_language": "fr",
      "application_number": "5212927",
      "expiry_date": "2035-12-30",
      "goods_services": [
        {
          "description": "Produits cosmétiques et préparations de toilette non médicamenteux ; produits de parfumerie ; huiles essentielles ; eau de Cologne ; eau de parfum ; eau de t...",
          "nice_class": "3"
        }
      ],
      "holders": [
        {
          "city": null,
          "country": null,
          "identifier": "542052766",
          "name": "CHANEL"
        }
      ],
      "id": "FR5212927",
      "image_url": "https://data.inpi.fr/image/marques/FR5212927",
      "last_record_kind": "Enregistrement avec modification",
      "mark_feature": "Word",
      "mark_kind": null,
      "mark_name": "COCO CHANEL",
      "nice_classes": [
        "3"
      ],
      "office": "FR",
      "opposition_period_end_date": null,
      "publication_date": "2026-05-15",
      "registration_date": "2026-05-15",
      "registration_number": null,
      "representatives": [],
      "status": "Marque enregistrée",
      "url": "https://data.inpi.fr/marques/FR5212927"
    }
  ],
  "kind": "trademark",
  "last_update": {
    "eu": "2026-09-18T03:25:13Z",
    "fr": "2026-09-18T03:23:57Z",
    "wo": "2026-09-18T03:27:51Z"
  },
  "missing_ids": [],
  "observed_at_ms": 1790188943255,
  "source": "data.inpi.fr"
}
```

### Notes

- Data comes from INPI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/inpi/get-trademarks.json`](../../../catalog/models/inpi/get-trademarks.json) · Store page: https://www.sandbase.ai/model/inpi/get-trademarks
