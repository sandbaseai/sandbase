# PubMed Full Text API: pricing, parameters and code examples

`pubmed/full-text` · data API · PubMed · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read the body of an open-access paper once you have its PMCID (from `search` with `db=pmc`, `summaries`, `article` identifiers or `resolve_ids`).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pubmed/full-text"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pubmed/full-text', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pubmed/full-text", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pubmed/full-text", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/pubmed/full-text` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | PMC article URL, e.g. `https://pmc.ncbi.nlm.nih.gov/articles/PMC3531190/`. Exactly one of `pmcid` and `url`.  |
| `pmcid` | string |  | PMC identifier with or without the `PMC` prefix (e.g. `PMC3531190`). Pattern: ^(PMC\|pmc)?[0-9]{1,9}$.  |
| `max_chars` | number |  | Stop adding passages once the returned text reaches this many characters (`truncated` becomes true).  |

## Details

This API retrieves the full text and metadata of open-access PubMed Central (PMC) articles parsed in reading order, including abstracts, headings, paragraphs, and captions. It requires either a numeric PMCID identifier (with or without the 'PMC' prefix) or a direct PMC article URL. Callers can optionally supply a character cap to truncate the returned text content.

### Use cases

- Extracting full experimental procedures and results sections from open-access biomedical literature for data mining.
- Parsing paper content section-by-section to generate automated summaries or ingest into retrieval-augmented generation (RAG) pipelines.
- Verifying article license terms and distribution rights prior to reusing full-text scientific content.
- Retrieving complete paragraph-level text for targeted keyword and entity extraction across specific sections like introductions or abstracts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pubmed/full-text" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"pmcid": "PMC7144067"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `max_chars` | number | No | Stop adding passages once the returned text reaches this many characters (`truncated` becomes true). |
| `pmcid` | string | No | PMC identifier with or without the `PMC` prefix (e.g. `PMC3531190`). Pattern: ^(PMC/pmc)?[0-9]{1,9}$. |
| `url` | string | No | PMC article URL, e.g. `https://pmc.ncbi.nlm.nih.gov/articles/PMC3531190/`. Exactly one of `pmcid` and `url`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "authors": [
    "Vanessa M. Macias"
  ],
  "availability": "full_text",
  "doi": "10.1534/g3.120.401133",
  "first_page": "1353",
  "issue": "4",
  "last_page": "1360",
  "license": "CC BY",
  "license_statement": "This is an open-access article distributed under the terms of the Creative Commons Attribution 4.0 International License (http://creativecommons.org/licenses...",
  "observed_at_ms": 1797239582905,
  "pmcid": "PMC7144067",
  "pmid": "32122959",
  "section_count": 66,
  "sections": [
    {
      "offset": 0,
      "section_type": "TITLE",
      "text": "Cas9-Mediated Gene-Editing in the Malaria Mosquito Anopheles stephensi by ReMOT Control",
      "type": "front"
    }
  ],
  "title": "Cas9-Mediated Gene-Editing in the Malaria Mosquito Anopheles stephensi by ReMOT Control",
  "total_chars": 31855,
  "truncated": false,
  "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7144067/",
  "volume": "10",
  "year": "2020"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `availability` | Indicates text availability, returning 'full_text', 'abstract_only', or 'not_in_open_access_subset'. |
| `authors[]` | List of full author names associated with the publication. |
| `license` | Open access distribution license governing the article, such as 'CC BY'. |
| `section_count` | Total count of individual text passages and headings parsed in the response. |
| `sections[].section_type` | Categorical label of the passage, such as 'TITLE', 'ABSTRACT', or 'INTRO'. |
| `sections[].offset` | The character offset position of the passage within the accumulated text stream. |
| `sections[].text` | The plain text body of the parsed section or paragraph. |
| `total_chars` | Total character count across all returned sections. |
| `truncated` | Boolean flag indicating whether the content was cut short by the max_chars parameter. |

### Notes

- Requests require exactly one identifier: either `pmcid` (e.g., 'PMC7144067' or '7144067') or a full PMC `url`.
- If an article is not part of the Open Access subset, `availability` will be 'not_in_open_access_subset' and `sections` will be empty; use [pubmed/article](/apis/pubmed/article) to retrieve abstracts for restricted records.
- PMC identifiers can be discovered or mapped from standard PMIDs using [pubmed/resolve-ids](/apis/pubmed/resolve-ids) or [pubmed/search](/apis/pubmed/search).
- Data comes from PubMed and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pubmed/full-text.json`](../../../catalog/models/pubmed/full-text.json) · Store page: https://www.sandbase.ai/model/pubmed/full-text
