# PubMed Related API: pricing, parameters and code examples

`pubmed/related` · data API · PubMed · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Expand from one paper to its neighbourhood: reviews on the same topic (`similar`), later work building on it (`cited_in`) or what it built on (`references`).

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pubmed/related", "pmid": "37742320"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pubmed/related', {'pmid': '37742320'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pubmed/related", {
  "pmid": "37742320"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pubmed/related", sandbase.Params{
	"pmid": "37742320",
})
```

Same call via the path form: `POST /v1/api/pubmed/related` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `kind` | string |  | Kind.  |
| `pmid` | string | yes | PubMed identifier, digits only (e.g. `37742320`). Pattern: ^[0-9]{1,9}$.  |
| `limit` | number |  | How many linked ids to return summaries for (and to list in `ids`).  |
| `include_summaries` | boolean |  | When false, return ids only (one upstream request).  |

## Details

Articles linked to one PMID through NCBI E-utilities elink (ep-21): `similar` (PubMed's computed similar-articles list, `pubmed_pubmed`, the article itself removed), `cited_in` (PubMed articles citing it, `pubmed_pubmed_citedin`) or `references` (its references that are in PubMed, `pubmed_pubmed_refs`). Returns every linked PMID count, the first `limit` ids and, unless disabled, their document summaries via esummary (ep-18). An unknown PMID is `not_found`; a known article with no links of that kind is a valid empty list.

### When to use

Expand from one paper to its neighbourhood: reviews on the same topic (`similar`), later work building on it (`cited_in`) or what it built on (`references`).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pubmed/related" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"pmid": "37742320"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `include_summaries` | boolean | No | When false, return ids only (one upstream request). |
| `kind` | string | No | Kind. |
| `limit` | number | No | How many linked ids to return summaries for (and to list in `ids`). |
| `pmid` | string | Yes | PubMed identifier, digits only (e.g. `37742320`). Pattern: ^[0-9]{1,9}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ids": [
    "32715554"
  ],
  "kind": "similar",
  "linkname": "pubmed_pubmed",
  "observed_at_ms": 1790282928697,
  "pmid": "37742320",
  "results": [
    {
      "authors": [
        "Chaverra-Rodriguez D"
      ],
      "cited_by_count_pmc": null,
      "db": "pubmed",
      "doi": "10.1111/imb.12663",
      "epub_date": "2020 Aug 19",
      "id": "32715554",
      "issue": "6",
      "journal": "Insect Mol Biol",
      "journal_full": "Insect molecular biology",
      "languages": [
        "eng"
      ],
      "last_author": "Akbari OS",
      "pages": "569-577",
      "pmcid": null,
      "pmid": "32715554",
      "pub_date": "2020 Dec",
      "publication_types": [
        "Journal Article"
      ],
      "record_status": "PubMed - indexed for MEDLINE",
      "title": "Germline mutagenesis of Nasonia vitripennis through ovarian delivery of CRISPR-Cas9 ribonucleoprotein.",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32715554/",
      "volume": "29"
    }
  ],
  "source_url": "https://pubmed.ncbi.nlm.nih.gov/?linkname=pubmed_pubmed&from_uid=37742320",
  "total_count": 99
}
```

### Notes

- Data comes from PubMed through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pubmed/related.json`](../../../catalog/models/pubmed/related.json) · Store page: https://www.sandbase.ai/model/pubmed/related
