# INPI Get Patent API: pricing, parameters and code examples

`inpi/get-patent` · data API · INPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

When the publication number with its country prefix is known.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "inpi/get-patent", "id": "EP1035843"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('inpi/get-patent', {'id': 'EP1035843'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("inpi/get-patent", {
  "id": "EP1035843"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "inpi/get-patent", sandbase.Params{
	"id": "EP1035843",
})
```

Same call via the path form: `POST /v1/api/inpi/get-patent` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Publication country code + number, e.g. EP1035843.  |

## Details

The INPI Get Patent API retrieves detailed patent records using a publication country code and number identifier. It returns bibliographic data including the title, abstract, application and publication dates, IPC classifications, priority claims, and associated applicants and inventors.

### Use cases

- Retrieve the full abstract and metadata for a known patent publication number.
- Verify patent ownership and inventor lists for intellectual property due diligence.
- Track priority application dates and country origins across international patent families.
- Collect International Patent Classification (IPC) codes to categorize technology domains.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/inpi/get-patent" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "EP1035843"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Publication country code + number, e.g. EP1035843. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "abstract": "The present invention relates to the use of an I h chanel modular in the manufacture of a medicament for use in psychiatry. To certain novel methanamine deri...",
  "applicants": [
    {
      "city": null,
      "country": "NL",
      "identifier": null,
      "name": "AKZO NOBEL NV"
    }
  ],
  "application": {
    "country": "EP",
    "date": "1998-10-14",
    "kind": "A",
    "number": "98966232"
  },
  "filing_language": "fr",
  "id": "EP1035843",
  "inventors": [
    {
      "city": null,
      "country": "NL",
      "identifier": null,
      "name": "DIJCKS FREDERICUS ANTONIUS"
    }
  ],
  "ipc_classes": [
    "G01N 33/50"
  ],
  "last_update": {
    "ccp": "2026-12-11T04:23:58Z",
    "eu": "2026-12-11T04:13:14Z",
    "fr": "2026-12-11T04:01:02Z",
    "wo": "2026-12-11T04:23:57Z"
  },
  "observed_at_ms": 1797262478336,
  "origin": "EP",
  "priority_claims": [
    {
      "country": "US",
      "date": "1997-10-14",
      "kind": "A",
      "number": "95035997"
    }
  ],
  "publication": {
    "country": "EP",
    "date": "2000-09-20",
    "kind": "A2",
    "number": "1035843"
  },
  "source": "data.inpi.fr",
  "title": "MODULATEURS DE CANAL I h?",
  "url": "https://data.inpi.fr/brevets/EP1035843"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | The unique publication identifier consisting of the country prefix and document number. |
| `title` | The registered title of the patent publication. |
| `abstract` | The text summary describing the technical disclosure of the patent. |
| `applicants[].name` | The legal name of an applicant organization or individual. |
| `inventors[].country` | The two-letter ISO country code associated with the inventor. |
| `application.date` | The filing date of the patent application in YYYY-MM-DD format. |
| `publication.kind` | The publication kind code denoting the document type and legal stage (e.g., A2). |
| `ipc_classes[]` | The International Patent Classification code assigned to the invention. |
| `priority_claims[].date` | The filing date of the priority document in YYYY-MM-DD format. |
| `url` | The canonical web URL for the patent entry on the data.inpi.fr portal. |

### Notes

- The input `id` parameter requires a two-letter country or regional prefix followed by the document number, such as `EP1035843`, `FR3145888`, or `WO9918941`.
- To find patent identifiers by keyword, applicant, or date criteria, use [inpi/search-patents](/apis/inpi/search-patents).
- Nested entity fields such as `city`, `identifier`, and `country` inside `applicants` and `inventors` can be null if not supplied in the source filing.
- Data comes from INPI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/inpi/get-patent.json`](../../../catalog/models/inpi/get-patent.json) · Store page: https://www.sandbase.ai/model/inpi/get-patent
