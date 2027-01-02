# ACL Anthology Paper Details API: pricing, parameters and code examples

`aclanthology/get-paper` · data API · ACL Anthology · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/acl-anthology.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=aclanthology%2Fget-paper#inspect)

**Price:** variable (reference: $0.002) · **Modes:** sync

Get publication metadata, direct PDF download links, and BibTeX citations for a specific paper using its ACL Anthology identifier or URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=aclanthology%2Fget-paper#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=aclanthology%2Fget-paper#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "aclanthology/get-paper", "paper_id": "P19-1001"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('aclanthology/get-paper', {'paper_id': 'P19-1001'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("aclanthology/get-paper", {
  "paper_id": "P19-1001"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "aclanthology/get-paper", sandbase.Params{
		"paper_id": "P19-1001",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/aclanthology/get-paper` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `paper_id` | string | yes | ACL Anthology paper ID (e.g. 2024.acl-long.1, P19-1001) or full aclanthology.org paper URL.  |
| `include_bibtex` | boolean |  | When true (default), also fetch the per-paper .bib citation.  |

## Details

The ACL Anthology Get Paper API retrieves metadata, publication attributes, direct PDF URLs, and BibTeX citations for a specific ACL Anthology paper. It requires a paper identifier or full paper URL, with an optional flag to include or exclude BibTeX data.

### Use cases

- Fetching structured BibTeX citations to automatically populate reference managers or bibliographies.
- Resolving direct PDF download links for automated academic document ingestion pipelines.
- Displaying author, DOI, and conference publication metadata on academic profile pages.
- Verifying publication dates and page ranges for citation auditing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/aclanthology/get-paper" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"paper_id": "2024.acl-long.1"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `include_bibtex` | boolean | No | When true (default), also fetch the per-paper .bib citation. |
| `paper_id` | string | Yes | ACL Anthology paper ID (e.g. 2024.acl-long.1, P19-1001) or full aclanthology.org paper URL. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "paper": {
    "address": "Bangkok, Thailand",
    "authors": [
      "Zhengxin Zhang"
    ],
    "bib_url": "https://aclanthology.org/2024.acl-long.1.bib",
    "bibtex": "@inproceedings{zhang-etal-2024-quantized,\n    title = \"Quantized Side Tuning: Fast and Memory-Efficient Tuning of Quantized Large Language Models\",\n    autho...",
    "booktitle": "Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)",
    "citekey": "zhang-etal-2024-quantized",
    "date_issued": "2024-08",
    "doi": "10.18653/v1/2024.acl-long.1",
    "editors": [
      "Lun-Wei Ku"
    ],
    "genre": "conference publication",
    "pages": "1-17",
    "paper_id": "2024.acl-long.1",
    "pdf_url": "https://aclanthology.org/2024.acl-long.1.pdf",
    "publisher": "Association for Computational Linguistics",
    "title": "Quantized Side Tuning: Fast and Memory-Efficient Tuning of Quantized Large Language Models",
    "url": "https://aclanthology.org/2024.acl-long.1/",
    "xml_url": "https://aclanthology.org/2024.acl-long.1.xml"
  },
  "source_url": "https://aclanthology.org/2024.acl-long.1.xml"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `paper.paper_id` | The canonical ACL Anthology paper identifier, such as 2024.acl-long.1. |
| `paper.title` | The full title of the published paper. |
| `paper.authors[]` | The full name of an author credited on the paper. |
| `paper.doi` | The Digital Object Identifier assigned to the publication. |
| `paper.date_issued` | The issue date in YYYY-MM format. |
| `paper.pages` | The page range of the paper within the volume (for example, 1-17). |
| `paper.pdf_url` | The direct URL to download the publication's PDF file. |
| `paper.bibtex` | The raw BibTeX formatted citation entry. |
| `source_url` | The URL of the MODS XML metadata file queried for the response. |

### Notes

- The paper_id parameter accepts either standard ACL IDs (e.g., 2024.acl-long.1, P19-1001) or full aclanthology.org URLs.
- Setting include_bibtex to false skips fetching the external .bib file, returning a null bibtex field to reduce request latency.
- To find paper IDs associated with an entire conference proceeding, query [aclanthology/list-volume-papers](list-volume-papers.md).
- Data comes from ACL Anthology and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/aclanthology/get-paper.json`](../../../catalog/models/aclanthology/get-paper.json) · Store page: https://www.sandbase.ai/model/aclanthology/get-paper
