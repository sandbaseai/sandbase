# Europe PMC Full Text API: pricing, parameters and code examples

`europepmc/full-text` · data API · Europe PMC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read an article's methods, results or data-availability statement when `search` or `get` shows `full_text: available`.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "europepmc/full-text"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('europepmc/full-text', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("europepmc/full-text", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "europepmc/full-text", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/europepmc/full-text` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string |  | PMID (`9500320`), PMCID (`PMC3257301`), Europe PMC preprint ID (`PPR1105504`), DOI (`10.1371/journal.ppat.1002485`, also `doi:...`) or a SOURCE:ID from `search`. Give `id` or `url`.  |
| `url` | string |  | An article URL instead of `id`: europepmc.org (`/article/MED/9500320`, `/abstract/MED/...`, `/articles/PMC3257301`), pubmed.ncbi.nlm.nih.gov, pmc.ncbi.nlm.nih.gov, doi.org, biorxiv.org or medrxiv.org.  |
| `sections` | array |  | Parts to return: `abstract`, `introduction`, `methods`, `results`, `discussion`, `conclusions`, `data_availability`, `acknowledgements`, `supplementary`, `other`, `figures`, `tables` (common spellings and headings such…  |
| `max_chars` | number |  | Most characters of text returned across the abstract, sections, captions and tables, in that order; `truncated` says when the cap was hit.  |

## Details

This API retrieves the full plain text of an open-access article or preprint from Europe PMC's JATS XML source, parsed into labeled sections such as introduction, methods, and results along with abstract, figure captions, and tables. It requires either an article identifier (PMID, PMCID, preprint ID, DOI) or a direct article URL. Text is only returned for articles distributed under compatible open licenses like CC0, CC BY, CC BY-SA, or CC BY-ND.

### Use cases

- Extract the methods section of an open-access paper for automated protocol analysis.
- Retrieve data availability statements and supplementary section details for reproducibility audits.
- Parse structured tables and figure captions to populate scientific knowledge graphs.
- Ingest plain-text article sections within character limits for machine learning and NLP pipelines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/europepmc/full-text" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "PMC3257301"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | No | PMID (`9500320`), PMCID (`PMC3257301`), Europe PMC preprint ID (`PPR1105504`), DOI (`10.1371/journal.ppat.1002485`, also `doi:...`) or a SOURCE:ID from `search`. Give `id` or `url`. |
| `max_chars` | number | No | Most characters of text returned across the abstract, sections, captions and tables, in that order; `truncated` says when the cap was hit. |
| `sections` | array<string> | No | Parts to return: `abstract`, `introduction`, `methods`, `results`, `discussion`, `conclusions`, `data_availability`, `acknowledgements`, `supplementary`, `other`, `figures`, `tables` (common spellings and headings such as `Materials and Methods` are accepted). Omit for the whole article (abstract, every section, figures and tables). When the article has no section of a requested kind, `message` names its parts and the output carries a `section_absent` warning. |
| `url` | string | No | An article URL instead of `id`: europepmc.org (`/article/MED/9500320`, `/abstract/MED/...`, `/articles/PMC3257301`), pubmed.ncbi.nlm.nih.gov, pmc.ncbi.nlm.nih.gov, doi.org, biorxiv.org or medrxiv.org. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "abstract": "Abstract\n\nLike many organisms the fungal pathogen Candida albicans senses changes in the environmental CO2 concentration. This response involves two major pr...",
  "attribution": {
    "terms_url": "https://www.ebi.ac.uk/about/terms-of-use",
    "text": "Cottier F, Raymond M, Kurzai O, Bolstad M, Leewattanapasuk W, Jiménez-López C, Lorenz MC, Sanglard D, Váchová L, Pavelka N, Palková Z, Mühlschlegel FA. The b..."
  },
  "availability": "available",
  "characters": 40000,
  "doi": "10.1371/journal.ppat.1002485",
  "europepmc_url": "https://europepmc.org/article/MED/22253597",
  "figures": [],
  "id": "MED:22253597",
  "license": {
    "commercial_reuse": true,
    "name": "CC BY",
    "statement": "This is an open-access article distributed under the terms of the Creative Commons Attribution License, which permits unrestricted use, distribution, and rep...",
    "url": null
  },
  "max_chars": 40000,
  "message": null,
  "observed_at_ms": 1797262636436,
  "pmcid": "PMC3257301",
  "pmid": "22253597",
  "sections": [
    {
      "kind": "introduction",
      "text": "Atmospheric carbon dioxide (CO2) with a concentration of 0.039% is not only central to the Earth's biogeochemical carbon cycle but is also sensed as a signal...",
      "title": "Introduction"
    }
  ],
  "source": "pubmed",
  "tables": [],
  "title": "The bZIP transcription factor Rca1p is a central regulator of a novel CO₂ sensing pathway in yeast.",
  "truncated": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `availability` | Availability status of the full text, returning 'available', 'license_restricted', or 'not_available'. |
| `characters` | The total number of text characters returned in the response payload. |
| `truncated` | A boolean indicating whether the output text was truncated because it reached the 'max_chars' limit. |
| `sections[].kind` | The normalized section category, such as 'introduction', 'results', or 'discussion'. |
| `sections[].title` | The original heading of the section as published in the article XML. |
| `sections[].text` | The extracted plain text content belonging to the section. |
| `attribution.text` | The required citation credit string under the article's open license terms. |
| `license.name` | The name of the license governing reuse, such as 'CC BY'. |
| `license.commercial_reuse` | A boolean stating whether the applied license permits commercial reuse. |

### Notes

- Identify documents using 'id' (accepting PMID, PMCID, Europe PMC preprint ID, or DOI) or provide an article 'url' from supported domains like europepmc.org, biorxiv.org, or doi.org.
- Use the 'sections' parameter to request specific parts (e.g., 'methods', 'results', 'tables'); if a requested part is missing, the response includes a 'section_absent' warning and lists present sections in 'message'.
- If an article is restricted to non-commercial use or lacks an open full-text XML license, the API omits the text and sets 'availability' to 'license_restricted' or 'not_available'.
- To check if an article has an accessible full text or to fetch basic metadata before requesting full content, check the 'full_text' status using [europepmc/search](/apis/europepmc/search) or [europepmc/get](/apis/europepmc/get).
- Data comes from Europe PMC and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/europepmc/full-text.json`](../../../catalog/models/europepmc/full-text.json) · Store page: https://www.sandbase.ai/model/europepmc/full-text
