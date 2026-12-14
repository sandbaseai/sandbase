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

The FDA Substances API queries the FDA Global Substance Registration System for chemical and biological substance records. It returns chemical structures, molecular formulas, systematic and commercial names, cross-system identifier mappings, and substance relationships. Queries require at least one identifier parameter such as a UNII, an external system code, or an exact substance name.

### Use cases

- Resolve a pharmaceutical ingredient name to its official 10-character UNII identifier.
- Map external taxonomy identifiers like WHO-ATC, RxNorm RXCUI, or CAS numbers directly to an FDA substance entry.
- Retrieve chemical structural data including molecular formula, molecular weight, SMILES string, and stereochemistry.
- Identify related chemical entities such as parent compounds, salts, impurities, and active moieties.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/substances-substances" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"unii": "362O9ITL9D"}'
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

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
  "observed_at_ms": 1797263111932,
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
      "version": "220"
    }
  ],
  "total_matching": 1
}
```

### Response fields

| Field | Meaning |
|---|---|
| `substances[].unii` | The 10-character alphanumeric Unique Ingredient Identifier assigned by the FDA. |
| `substances[].name` | The primary preferred display name for the registered substance. |
| `substances[].substance_class` | The general category of the substance, such as chemical or polymer. |
| `substances[].molecular_weight` | The calculated molecular weight of the substance in atomic mass units (g/mol). |
| `substances[].smiles` | The Simplified Molecular Input Line Entry System (SMILES) chemical structure representation. |
| `substances[].codes[].code` | The identifier value assigned to this substance in an external registry or classification system. |
| `substances[].codes[].code_system` | The naming authority or database for the external code, such as WHO-ATC or RXCUI. |
| `substances[].names[].name` | An alternate name, synonym, or brand designation for the substance. |
| `substances[].relationships[].type` | The nature of the relationship to another substance, such as ACTIVE MOIETY or IMPURITY->PARENT. |
| `total_matching` | The total number of substance records that match the query parameters. |

### Notes

- Substance name lookups require full, exact matching (case-insensitive across several casing variations); partial substring searches do not return results.
- UNII search parameters must match the 10-character alphanumeric format ^ *[A-Za-z0-9]{10} *$.
- Pagination is controlled using the `limit` and `skip` query parameters, with next page offsets indicated by `next_skip`.
- To find finished drug products containing a specific active substance, query [fda/records-drug-ndc](/apis/fda/records-drug-ndc) or [fda/records-drug-labels](/apis/fda/records-drug-labels).
- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/substances-substances.json`](../../../catalog/models/fda/substances-substances.json) · Store page: https://www.sandbase.ai/model/fda/substances-substances
