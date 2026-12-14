# PubMed Related API: pricing, parameters and code examples

`pubmed/related` · data API · PubMed · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Expand from one paper to its neighbourhood: reviews on the same topic (`similar`), later work building on it (`cited_in`) or what it built on (`references`).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API retrieves articles linked to a target PubMed identifier by topic similarity, incoming citations, or cited references. It accepts a numeric PubMed ID along with optional parameters to specify the link type, restrict the result count, and toggle metadata summaries. Responses include the total link count, an array of matching PMIDs, and article summary records.

### Use cases

- Discovering related research papers on the same topic as a seed article using the similar relationship.
- Tracking downstream studies that cite a target paper by querying the cited_in link type.
- Retrieving the PubMed-indexed bibliography of an article using the references relationship.
- Fetching a lightweight list of related PMIDs without metadata payloads by disabling summary generation.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ids": [
    "32715554"
  ],
  "kind": "similar",
  "linkname": "pubmed_pubmed",
  "observed_at_ms": 1797150599354,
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

### Response fields

| Field | Meaning |
|---|---|
| `pmid` | The PubMed identifier of the seed article queried. |
| `kind` | The relationship type queried, such as similar, cited_in, or references. |
| `total_count` | Total number of linked PubMed articles matching the selected relationship. |
| `ids[]` | PubMed identifier of a linked article, returned up to the specified limit. |
| `results[].title` | Full title of the linked article. |
| `results[].doi` | Digital Object Identifier (DOI) assigned to the linked article. |
| `results[].authors[]` | Author name formatted as surname followed by initials. |
| `results[].pmcid` | PubMed Central identifier string (e.g., PMC7144067), or null if unavailable. |
| `results[].cited_by_count_pmc` | Number of times the linked article was cited within PubMed Central, or null if unavailable. |

### Notes

- The pmid parameter must be a string containing 1 to 9 digits matching ^[0-9]{1,9}$.
- Setting include_summaries to false skips document metadata generation and returns only the ids array.
- An unrecognized PMID returns not_found, while a valid PMID with zero related records returns an empty list.
- To retrieve metadata for arbitrary article IDs without calculating relationship links, use [pubmed/summaries](/apis/pubmed/summaries).
- Data comes from PubMed and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pubmed/related.json`](../../../catalog/models/pubmed/related.json) · Store page: https://www.sandbase.ai/model/pubmed/related
