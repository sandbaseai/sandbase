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
  -d '{"model": "inpi/get-trademarks", "ids": ["FR5212927"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('inpi/get-trademarks', {'ids': ['FR5212927']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("inpi/get-trademarks", {
  "ids": [
    "FR5212927"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "inpi/get-trademarks", sandbase.Params{
	"ids": []any{"FR5212927"},
})
```

Same call via the path form: `POST /v1/api/inpi/get-trademarks` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `ids` | array | yes | Trademark ids: office code (FR, EM, WO) followed by the application number.  |

## Details

The INPI Get Trademarks API returns detailed trademark records, including legal status, Nice classifications, filing and expiration dates, applicants, holders, and mark image links. It requires a list of trademark identifiers consisting of an office prefix (FR, EM, or WO) and an application number.

### Use cases

- Retrieve complete goods and services classifications and status history after finding identifiers with inpi/search-trademarks.
- Monitor trademark expiration and opposition deadlines across French, European, and international filings.
- Verify current trademark ownership and corporate registration numbers for French brand holders.
- Download official trademark logo images and classification data for IP portfolio reporting.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/inpi/get-trademarks" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ids": ["FR5212927"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ids` | array<string> | Yes | Trademark ids: office code (FR, EM, WO) followed by the application number. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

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
    "eu": "2026-12-11T04:32:51Z",
    "fr": "2026-12-11T04:29:40Z",
    "wo": "2026-12-11T04:37:13Z"
  },
  "missing_ids": [],
  "observed_at_ms": 1797262481227,
  "source": "data.inpi.fr"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of trademark records returned in the response. |
| `items[].id` | The trademark identifier formed by combining the two-letter office code and the application number, such as FR5212927. |
| `items[].status` | The current legal status of the trademark registration. |
| `items[].application_date` | The date when the trademark application was filed, formatted as YYYY-MM-DD. |
| `items[].expiry_date` | The date when the trademark registration will expire, formatted as YYYY-MM-DD. |
| `items[].goods_services[].nice_class` | The Nice classification class number assigned to the protected category of goods or services. |
| `items[].goods_services[].description` | The detailed textual description of the goods or services covered under the specified Nice class. |
| `items[].applicants[].identifier` | The national company identification number for the applicant, such as a French SIREN number. |
| `items[].image_url` | The direct URL to the trademark's visual representation image file. |
| `missing_ids` | A list of requested trademark IDs that were not found in the registry. |

### Notes

- Pass up to 20 identifiers per request in the `ids` array, formatted as the office prefix (`FR`, `EM`, or `WO`) directly followed by the application number.
- Identifiers that do not exist or return no data are listed in the `missing_ids` array instead of failing the request.
- Use [inpi/search-trademarks](/apis/inpi/search-trademarks) to discover trademark IDs by brand name, applicant, or classification before fetching full records.
- French applicant identifiers often correspond to SIREN numbers, which can be further investigated using [inpi/get-company](/apis/inpi/get-company).
- Data comes from INPI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/inpi/get-trademarks.json`](../../../catalog/models/inpi/get-trademarks.json) · Store page: https://www.sandbase.ai/model/inpi/get-trademarks
