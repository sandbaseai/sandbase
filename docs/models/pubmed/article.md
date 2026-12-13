# PubMed Article API: pricing, parameters and code examples

`pubmed/article` · data API · PubMed · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

After `search` or `resolve_ids`, to read the abstract, MeSH indexing, affiliations, funding or references of one article.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pubmed/article"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pubmed/article', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pubmed/article", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pubmed/article", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/pubmed/article` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string |  | Alias of `pmid`. A number is accepted.  |
| `url` | string |  | PubMed article URL, e.g. `https://pubmed.ncbi.nlm.nih.gov/37742320/`. Exactly one of `pmid` and `url`.  |
| `pmid` | string |  | PubMed identifier, digits only (e.g. `37742320`). A number is accepted. `id` is an alias.  |
| `include_references` | boolean |  | Include the reference list (`references`); false returns `reference_count` only.  |

## Details

One PubMed record in full from NCBI E-utilities efetch XML (ep-19): title, abstract (plain text plus labelled sections for structured abstracts), authors with affiliations and ORCID, journal and issue, publication date and history, language, publication types, MeSH headings with qualifiers and major-topic flags, keywords, chemicals, grants, conflict-of-interest statement, identifiers (PMID, DOI, PMCID, PII) and the reference list with PMIDs where PubMed has them. NCBI Bookshelf records (GeneReviews, StatPearls, LiverTox, LactMed chapters and whole books) return the same shape with the journal fields null plus a `book` object (book title, NBK accession, publisher, editors). Accepts a PMID (`id` is an alias, and a number is accepted) or a `pubmed.ncbi.nlm.nih.gov/{pmid}/` URL. An unknown PMID is `not_found`. Unknown options are rejected by name.

### When to use

After `search` or `resolve_ids`, to read the abstract, MeSH indexing, affiliations, funding or references of one article.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pubmed/article" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | No | Alias of `pmid`. A number is accepted. |
| `include_references` | boolean | No | Include the reference list (`references`); false returns `reference_count` only. |
| `pmid` | string | No | PubMed identifier, digits only (e.g. `37742320`). A number is accepted. `id` is an alias. |
| `url` | string | No | PubMed article URL, e.g. `https://pubmed.ncbi.nlm.nih.gov/37742320/`. Exactly one of `pmid` and `url`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "378dc9b34955878b483a0006d8c26d50914dcbb5bd194b1d9ce4b7a56ccc1a9d",
      "capability": "publications/article",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: one of `pmid` or `url` is required",
        "status": 400
      },
      "feedbackRef": "axw0HIdXAbh",
      "feedbackToken": "v1.WyIzNzhkYzliMzQ5NTU4NzhiNDgzYTAwMDZkOGMyNmQ1MDkxNGRjYmI1YmQxOTRiMWQ5Y2U0YjdhNTZjY2MxYTlkIiwicHVibWVkLW5jYmktbmxtLW5paC1nb3YiLCJwdWJsaWNhdGlvbnMvYXJ0aWNsZS...",
      "provider": "pubmed-ncbi-nlm-nih-gov",
      "providerRequestId": "298c1628-651d-4a1b-a9bf-33b31c2b08d2",
      "workflowRunId": "298c1628-651d-4a1b-a9bf-33b31c2b08d2"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from PubMed through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pubmed/article.json`](../../../catalog/models/pubmed/article.json) · Store page: https://www.sandbase.ai/model/pubmed/article
