# ORCID Researcher Profile API: pricing, parameters and code examples

`orcid/get-profile` · data API · ORCID · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/orcid.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=orcid%2Fget-profile#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Inspect a researcher's public bio, affiliations, and profile metadata by ORCID iD.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=orcid%2Fget-profile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=orcid%2Fget-profile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "orcid/get-profile", "orcid": "https://orcid.org/0000-0002-1825-0097"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('orcid/get-profile', {'orcid': 'https://orcid.org/0000-0002-1825-0097'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("orcid/get-profile", {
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
	result, err := c.Run(ctx, "orcid/get-profile", sandbase.Params{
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

Same call via the path form: `POST /v1/api/orcid/get-profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `orcid` | string | yes | ORCID iD (e.g. 0000-0002-1825-0097) or https://orcid.org/... URL.  |

## Details

This API retrieves public profile metadata for a researcher using their ORCID identifier or profile URL. It returns biographical details, names, recorded employments, educations, keywords, and the total count of linked research works.

### Use cases

- Displaying verified author affiliations and biographies on academic publisher platforms.
- Populating researcher profiles automatically within institutional faculty directories.
- Checking an applicant's recorded employment history and credentials during grant reviews.
- Indexing researcher subject tags and research keywords for reviewer matching systems.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/orcid/get-profile" \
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
  "biography": "Josiah Carberry is a fictitious person. This account is used as a demonstration account by ORCID, CrossRef and others who wish to demonstrate the interaction...",
  "credit_name": null,
  "educations": [],
  "emails": [],
  "employments": [
    "Wesleyan University"
  ],
  "family_name": "Carberry",
  "given_names": "Josiah",
  "keywords": [
    "psychoceramics"
  ],
  "orcid": "0000-0002-1825-0097",
  "uri": "https://orcid.org/0000-0002-1825-0097",
  "works_count": 6
}
```

### Response fields

| Field | Meaning |
|---|---|
| `orcid` | The standard 16-digit ORCID identifier formatted as four hyphen-separated blocks. |
| `uri` | The full HTTPS web address for the researcher's public profile page. |
| `given_names` | The first or given name of the researcher. |
| `family_name` | The last name or surname of the researcher. |
| `biography` | The free-text biographical summary provided by the researcher. |
| `employments[]` | An organization or institution where the researcher has logged an employment affiliation. |
| `keywords[]` | A research topic or discipline tag listed on the researcher's profile. |
| `works_count` | The total integer count of public works associated with this profile. |

### Notes

- The `orcid` parameter accepts either a hyphenated 16-character identifier or a full URL prefixed with `https://orcid.org/`.
- Fields such as `educations` and `emails` return empty arrays if the researcher has not populated them or has marked them as private.
- To look up the actual publication records summarized in `works_count`, use [orcid/get-works](get-works.md).
- If you need to discover a researcher's identifier by name, use [orcid/search-researchers](search-researchers.md).
- Data comes from ORCID and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/orcid/get-profile.json`](../../../catalog/models/orcid/get-profile.json) · Store page: https://www.sandbase.ai/model/orcid/get-profile
