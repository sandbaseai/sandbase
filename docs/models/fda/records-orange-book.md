# FDA Records Orange Book API: pricing, parameters and code examples

`fda/records-orange-book` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Check generic equivalence ratings, patent expiries, patent use codes and exclusivities for a drug, e.g.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/records-orange-book"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/records-orange-book', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/records-orange-book", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/records-orange-book", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fda/records-orange-book` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `skip` | number |  | Skip.  |
| `limit` | number |  | Products per page, ordered by application then product number.  |
| `ingredient` | string |  | Active ingredient words, e.g. tirzepatide or atorvastatin calcium; matches ingredient names containing them. Pattern: ^[^"\\]+$.  |
| `trade_name` | string |  | Proprietary name words, e.g. Lipitor. Pattern: ^[^"\\]+$.  |
| `application_number` | string |  | Orange Book application, e.g. NDA020702, ANDA076477 or 020702; returns every product of that application. No match is not_found. Pattern: ^(NDA\|ANDA\|N\|A)?[0-9]{6}$.  |

## Details

Orange Book products for one application, active ingredient or trade name, each with therapeutic equivalence (TE) codes, RLD and reference-standard flags, approval date, listed patents (expiry, drug substance and product flags, every patent use code, delist request) and exclusivities with expiry. Products come from openFDA's Orange Book API; patents and exclusivities come from FDA's monthly Orange Book data file, read by byte range, because openFDA keeps only one use code per patent. A listed patent is the applicant's submission, not a finding on validity or infringement.

### When to use

Check generic equivalence ratings, patent expiries, patent use codes and exclusivities for a drug, e.g. to estimate generic entry. Search by ingredient or trade name, or pass application_number (NDA020702) for every product of one application. ANDA products carry no patents; biologics (BLA) are not in the Orange Book.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/records-orange-book" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `application_number` | string | No | Orange Book application, e.g. NDA020702, ANDA076477 or 020702; returns every product of that application. No match is not_found. Pattern: ^(NDA/ANDA/N/A)?[0-9]{6}$. |
| `ingredient` | string | No | Active ingredient words, e.g. tirzepatide or atorvastatin calcium; matches ingredient names containing them. Pattern: ^[^"\\]+$. |
| `limit` | number | No | Products per page, ordered by application then product number. |
| `skip` | number | No | Skip. |
| `trade_name` | string | No | Proprietary name words, e.g. Lipitor. Pattern: ^[^"\\]+$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "last_updated": "2026-10-16",
  "next_skip": 2,
  "observed_at_ms": 1792445841987,
  "orange_book_file": {
    "file_name": "EOBZIP_2026_09.zip",
    "last_modified": "Tue, 13 Oct 2026 16:09:04 GMT",
    "source_url": "https://www.fda.gov/media/76860/download"
  },
  "pagination_truncated": false,
  "products": [
    {
      "applicant": "ELI LILLY AND CO",
      "applicant_full_name": "ELI LILLY AND CO",
      "application_number": "NDA215866",
      "approval_date": "2022-05-13",
      "approved_prior_to_1982": false,
      "dosage_form": "SOLUTION",
      "exclusivities": [
        {
          "code": "NCE",
          "expiration_date": "2027-05-13"
        }
      ],
      "ingredients": [
        {
          "name": "TIRZEPATIDE",
          "strength": "2.5MG/0.5ML (2.5MG/0.5ML)"
        }
      ],
      "marketing_status": "HUMAN PRESCRIPTION DRUG",
      "orange_book_url": "https://www.accessdata.fda.gov/scripts/cder/ob/patent_info.cfm?Product_No=001&Appl_No=215866&Appl_type=N",
      "patents": [
        {
          "delist_requested": false,
          "drug_product": false,
          "drug_substance": false,
          "expiration_date": "2041-12-30",
          "patent_number": "12295987",
          "submission_date": "2025-06-11",
          "use_codes": [
            "U-4192"
          ]
        }
      ],
      "product_number": "001",
      "reference_listed_drug": true,
      "reference_standard": true,
      "route": "SUBCUTANEOUS",
      "te_codes": [],
      "trade_name": "MOUNJARO (AUTOINJECTOR)"
    }
  ],
  "skip": 0,
  "source_url": "https://api.fda.gov/drug/orangebook.json?search=products.application_number%3A%22215866%22+AND+products.application_type%3A%22N%22&sort=products.application_...",
  "total_matching": 24
}
```

### Notes

- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-orange-book.json`](../../../catalog/models/fda/records-orange-book.json) · Store page: https://www.sandbase.ai/model/fda/records-orange-book
