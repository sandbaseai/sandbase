# FDA Substances API: pricing, parameters and code examples

`fda/substances-substances` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Resolve an ingredient to its UNII or a UNII to its names, map between CAS, ATC, MeSH and RxNorm codes, or find a salt's active moiety.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/substances-substances"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/substances-substances', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/substances-substances", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/substances-substances", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fda/substances-substances` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `code` | string |  | One code from another system, e.g. CAS 103-90-2 or RXCUI 161.  |
| `name` | string |  | Exact substance name, e.g. acetaminophen or sodium chloride; tried as typed and in upper, lower, title and sentence case.  |
| `skip` | number |  | Skip.  |
| `unii` | string |  | UNII, e.g. 362O9ITL9D. Pattern: ^ *[A-Za-z0-9]{10} *$.  |
| `limit` | number |  | Limit.  |

## Details

Look up FDA's substance registry (UNIIs from the Global Substance Registration System) through openFDA by UNII, name or code: display name, substance class, definition level, molecular formula, weight, SMILES and stereochemistry for chemicals, every name with its type (official, systematic, brand, common, code), codes in other systems (CAS, WHO-ATC, MeSH, RxNorm RXCUI, NCI Thesaurus, PubChem and others) and related substances such as active moieties, salts and metabolites.

### When to use

Resolve an ingredient to its UNII or a UNII to its names, map between CAS, ATC, MeSH and RxNorm codes, or find a salt's active moiety. A name must equal one of a substance's names apart from casing, so partial names find nothing; use unii when you have it. Use drug_labels or drug_ndc for products containing the substance.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/substances-substances" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `code` | string | No | One code from another system, e.g. CAS 103-90-2 or RXCUI 161. |
| `limit` | number | No | Limit. |
| `name` | string | No | Exact substance name, e.g. acetaminophen or sodium chloride; tried as typed and in upper, lower, title and sentence case. |
| `skip` | number | No | Skip. |
| `unii` | string | No | UNII, e.g. 362O9ITL9D. Pattern: ^ *[A-Za-z0-9]{10} *$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "last_updated": "2026-09-09",
  "license": {
    "attribution": "Data provided by the U.S. Food and Drug Administration (https://open.fda.gov): Substance data, UNII (other/substance). Use does not imply FDA endorsement.",
    "name": "Public domain (CC0 1.0 Universal)",
    "url": "https://open.fda.gov/license/"
  },
  "next_skip": null,
  "observed_at_ms": 1793395070816,
  "pagination_truncated": false,
  "skip": 0,
  "source_url": "https://api.fda.gov/other/substance.json?search=unii%3A%22362O9ITL9D%22&skip=0&limit=5",
  "substances": [
    {
      "codes": [
        {
          "code": "N02BE01",
          "code_system": "WHO-ATC",
          "type": "PRIMARY"
        }
      ],
      "definition_level": "COMPLETE",
      "molecular_formula": "C8H9NO2",
      "molecular_weight": 151.1629,
      "name": "Acetaminophen",
      "names": [
        {
          "name": "4′-Hydroxyacetanilide",
          "type": "sys"
        }
      ],
      "relationships": [
        {
          "name": "Acetaminophen",
          "type": "ACTIVE MOIETY",
          "unii": "362O9ITL9D"
        }
      ],
      "smiles": "CC(=O)Nc1ccc(cc1)O",
      "source_url": "https://api.fda.gov/other/substance.json?search=unii%3A%22362O9ITL9D%22&limit=1",
      "stereochemistry": "ACHIRAL",
      "substance_class": "chemical",
      "unii": "362O9ITL9D",
      "version": "163"
    }
  ],
  "total_matching": 1
}
```

### Notes

- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/substances-substances.json`](../../../catalog/models/fda/substances-substances.json) · Store page: https://www.sandbase.ai/model/fda/substances-substances
