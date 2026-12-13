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

The PubMed Article API retrieves full metadata for a single PubMed or NCBI Bookshelf record, including titles, abstracts, author affiliations, MeSH terms, identifiers, and references. It requires either a numeric PubMed ID (`pmid` or `id`) or a direct PubMed URL (`url`). An optional boolean flag allows users to include full reference lists or only return total reference counts.

### Use cases

- Extract structured abstracts and author affiliations following an initial query to [pubmed/search](/apis/pubmed/search).
- Inspect MeSH headings, chemical tags, and grant details to categorize research topics and funding sources.
- Retrieve citation lists and mapped PMIDs to trace bibliographies across related studies.
- Parse chapter details and editor metadata for NCBI Bookshelf entries such as StatPearls or GeneReviews.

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

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | An array containing execution records, error details, and status metadata for the article lookup request. |
| `alexandria[].alexandriaId` | A unique hexadecimal identifier assigned to the specific execution instance. |
| `alexandria[].capability` | The capability path invoked for this operation, returned as 'publications/article'. |
| `alexandria[].error.code` | A machine-readable error code describing why the request failed, such as 'invalid_option'. |
| `alexandria[].error.message` | A descriptive error message explaining missing or malformed query parameters. |
| `alexandria[].error.status` | The HTTP status code associated with the error, such as 400. |
| `alexandria[].provider` | The upstream data source provider identifier, formatted as 'pubmed-ncbi-nlm-nih-gov'. |
| `creditsCost` | The integer transaction cost charged for executing the query, which is 0 for failed validation requests. |

### Notes

- You must supply exactly one identifier: either `pmid` (or its alias `id`, which accepts digits as a string or number) or a standard `url` matching `https://pubmed.ncbi.nlm.nih.gov/{pmid}/`.
- Setting `include_references` to `false` omits the full reference list array and only returns `reference_count`.
- If an unrecognized identifier is provided, the API returns a `not_found` error, while unrecognized parameter keys are rejected by name.
- To look up PMIDs from other persistent identifiers like DOIs or PMCIDs before calling this endpoint, use [pubmed/resolve-ids](/apis/pubmed/resolve-ids).
- Data comes from PubMed and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pubmed/article.json`](../../../catalog/models/pubmed/article.json) · Store page: https://www.sandbase.ai/model/pubmed/article
