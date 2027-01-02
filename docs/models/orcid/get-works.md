# ORCID Researcher Works API: pricing, parameters and code examples

`orcid/get-works` · data API · ORCID · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/orcid.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=orcid%2Fget-works#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Retrieve the bibliography of publications and outputs linked to an ORCID iD.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=orcid%2Fget-works#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=orcid%2Fget-works#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "orcid/get-works", "orcid": "https://orcid.org/0000-0002-1825-0097"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('orcid/get-works', {'orcid': 'https://orcid.org/0000-0002-1825-0097'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("orcid/get-works", {
  "orcid": "https://orcid.org/0000-0002-1825-0097"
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
	result, err := c.Run(ctx, "orcid/get-works", sandbase.Params{
		"orcid": "https://orcid.org/0000-0002-1825-0097",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/orcid/get-works` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `orcid` | string | yes | ORCID iD (e.g. 0000-0002-1825-0097) or https://orcid.org/... URL.  |

## Details

This API retrieves public scholarly works and publication metadata associated with a researcher's ORCID record. It requires a single input: an ORCID iD formatted as a 16-character string or as a full orcid.org URL. The response returns aggregate totals along with individual work records, including titles, publication years, output types, and DOIs.

### Use cases

- Populate faculty and researcher directory pages with their external publication history.
- Compile verified publication lists and DOIs for academic grant reporting or tenure evaluations.
- Sync bibliography data into institutional repositories and citation management tools.
- Analyze an author's research output by year and publication type.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/orcid/get-works" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"orcid": "0000-0002-1825-0097"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `orcid` | string | Yes | ORCID iD (e.g. 0000-0002-1825-0097) or https://orcid.org/... URL. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "orcid": "0000-0002-1825-0097",
  "total": 6,
  "works": [
    {
      "doi": "10.5555/12345680",
      "journal_title": null,
      "publication_year": 2012,
      "put_code": 9543020,
      "title": "A Methodology for the Emulation of Architecture",
      "url": null,
      "work_type": "journal-article"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `orcid` | The 16-character hyphenated ORCID identifier corresponding to the queried profile. |
| `total` | The total count of public works listed on the researcher's profile. |
| `works[]` | A list of scholarly works and research outputs recorded on the profile. |
| `works[].doi` | The Digital Object Identifier assigned to the work, or null if not provided. |
| `works[].journal_title` | The publication venue or journal name for the work, or null if not specified. |
| `works[].publication_year` | The four-digit calendar year when the work was published. |
| `works[].put_code` | An integer identifier assigned by ORCID to uniquely identify this work entry within the profile. |
| `works[].title` | The full title of the publication or research output. |
| `works[].url` | A direct web link to the publication, or null if unlisted. |
| `works[].work_type` | The category of the scholarly output, such as 'journal-article'. |

### Notes

- The `orcid` parameter accepts either a bare 16-character identifier (e.g., `0000-0002-1825-0097`) or a full URL (`https://orcid.org/0000-0002-1825-0097`).
- Attributes such as `doi`, `journal_title`, and `url` will be `null` if the contributor did not include them when registering the work.
- To look up an author's ORCID iD prior to fetching works, use [orcid/search-researchers](search-researchers.md).
- To retrieve biographical details and employment history instead of publications, use [orcid/get-profile](get-profile.md).
- Data comes from ORCID and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/orcid/get-works.json`](../../../catalog/models/orcid/get-works.json) · Store page: https://www.sandbase.ai/model/orcid/get-works
