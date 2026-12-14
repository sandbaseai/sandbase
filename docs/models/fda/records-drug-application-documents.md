# FDA Records Drug Application Documents API: pricing, parameters and code examples

`fda/records-drug-application-documents` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find an application's approval letters, labels or FDA reviews and their dates, e.g.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/records-drug-application-documents", "application_number": "NDA020702"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/records-drug-application-documents', {'application_number': 'NDA020702'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/records-drug-application-documents", {
  "application_number": "NDA020702"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/records-drug-application-documents", sandbase.Params{
	"application_number": "NDA020702",
})
```

Same call via the path form: `POST /v1/api/fda/records-drug-application-documents` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `application_number` | string | yes | Drugs@FDA application, e.g. NDA020702, ANDA076477 or BLA761069. No match is not_found. Pattern: ^(NDA\|ANDA\|BLA)[0-9]{6}$.  |

## Details

Drugs@FDA documents for one NDA, ANDA or BLA: approval and action letters, labels, reviews, summary reviews, medication guides and other documents with type, date and URL, newest first, each with its submission (type, number, status, status date, class). Read from openFDA's Drugs@FDA dataset, whose documents match the Drugs@FDA application page. A document's presence is not proof that the product is currently approved or marketed.

### When to use

Find an application's approval letters, labels or FDA reviews and their dates, e.g. the original approval letter or the latest label PDF. Use the application_number from orange_book or drug_applications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/records-drug-application-documents" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"application_number": "NDA020702"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `application_number` | string | Yes | Drugs@FDA application, e.g. NDA020702, ANDA076477 or BLA761069. No match is not_found. Pattern: ^(NDA/ANDA/BLA)[0-9]{6}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "application_number": "NDA020702",
  "brand_names": [
    "LIPITOR"
  ],
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "documents": [
    {
      "date": "2024-04-03",
      "document_id": "78041",
      "submission_class": "Labeling",
      "submission_number": "81",
      "submission_status": "AP",
      "submission_status_date": "2024-04-02",
      "submission_type": "SUPPL",
      "title": null,
      "type": "Letter",
      "url": "https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2024/020702Orig1s081ltr.pdf"
    }
  ],
  "documents_total": 90,
  "drugs_at_fda_url": "https://www.accessdata.fda.gov/scripts/cder/daf/index.cfm?event=overview.process&ApplNo=020702",
  "last_updated": "2026-12-11",
  "observed_at_ms": 1797196917632,
  "source_url": "https://api.fda.gov/drug/drugsfda.json?search=application_number%3A%22NDA020702%22&limit=1",
  "sponsor_name": "UPJOHN"
}
```

### Notes

- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-drug-application-documents.json`](../../../catalog/models/fda/records-drug-application-documents.json) · Store page: https://www.sandbase.ai/model/fda/records-drug-application-documents
