# Europe PMC Full Text API: pricing, parameters and code examples

`europepmc/full-text` · data API · Europe PMC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Read an article's methods, results or data-availability statement when `search` or `get` shows `full_text: available`.

## Pricing

- **$0.01 per call** (USD)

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

Full text of one open-access article or preprint from Europe PMC's JATS XML, as plain-text sections (introduction, methods, results, discussion, conclusions, data availability, acknowledgements, supplementary, other) with their headings, plus the abstract, figure captions and tables as rows of cells. Text is returned only when Europe PMC lists the article as open access under CC0, CC BY, CC BY-SA or CC BY-ND and the article's own licence statement agrees; otherwise `availability` is `license_restricted` (CC BY-NC variants, free-to-read only) or `not_available` (no open full text) with a message and the europepmc.org link, and no text. This covers PMC articles and the preprints whose full text only Europe PMC holds (bioRxiv, medRxiv, Research Square). `sections` picks parts (`abstract`, `introduction`, `methods`, `results`, `discussion`, `conclusions`, `data_availability`, `acknowledgements`, `supplementary`, `other`, `figures`, `tables`, in any common spelling) and `max_chars` caps the total; when the article has no part of a requested kind, `message` says so and lists the parts it has. `attribution` is the credit line the licence requires. Unknown identifiers are `not_found`.

### When to use

Read an article's methods, results or data-availability statement when `search` or `get` shows `full_text: available`. For anything else, `get` returns the abstract and links.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/europepmc/full-text" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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
  "alexandria": [
    {
      "alexandriaId": "9c92cc00086114bb84e75e7f199acc4742b5890bc535e5e6e19a9054d505ee3e",
      "capability": "publications/full_text",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: id: give `id` (PMID, PMCID, PPR ID, DOI or SOURCE:ID) or `url`",
        "status": 400
      },
      "feedbackRef": "aj-SaLcuS38",
      "feedbackToken": "v1.WyI5YzkyY2MwMDA4NjExNGJiODRlNzVlN2YxOTlhY2M0NzQyYjU4OTBiYzUzNWU1ZTZlMTlhOTA1NGQ1MDVlZTNlIiwiZXVyb3BlcG1jLW9yZyIsInB1YmxpY2F0aW9ucy9mdWxsX3RleHQiLDE3OTcxNj...",
      "provider": "europepmc-org",
      "providerRequestId": "28c5a232-8621-4213-8346-5e982885b435",
      "workflowRunId": "28c5a232-8621-4213-8346-5e982885b435"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Europe PMC through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/europepmc/full-text.json`](../../../catalog/models/europepmc/full-text.json) · Store page: https://www.sandbase.ai/model/europepmc/full-text
