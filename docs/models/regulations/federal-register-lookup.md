# Regulations.gov Federal Register Lookup API: pricing, parameters and code examples

`regulations/federal-register-lookup` · data API · Regulations.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/regulations-gov.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=regulations%2Ffederal-register-lookup#inspect)

**Price:** variable (reference: $0.002) · **Modes:** sync

You start from a Federal Register citation and need the authoritative regulations.gov docket before calling `docket`, `documents` or `comments`.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=regulations%2Ffederal-register-lookup#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=regulations%2Ffederal-register-lookup#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "regulations/federal-register-lookup", "fr_doc_num": "E6-08814"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('regulations/federal-register-lookup', {'fr_doc_num': 'E6-08814'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("regulations/federal-register-lookup", {
  "fr_doc_num": "E6-08814"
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
	result, err := c.Run(ctx, "regulations/federal-register-lookup", sandbase.Params{
		"fr_doc_num": "E6-08814",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/regulations/federal-register-lookup` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `fr_doc_num` | string | yes | Federal Register document number, e.g. `2024-31227`. Pattern: ^[A-Za-z0-9]{1,4}-[0-9]{1,7}$.  |
| `expected_docket_id` | string |  | Docket id you expect (as printed in the FR document); compared with what regulations.gov returns. Pattern: ^[A-Za-z0-9][A-Za-z0-9_.-]{1,79}$.  |

## Details

This API resolves a Federal Register document number to its corresponding Regulations.gov docket IDs and document records. It requires a valid Federal Register document number and can optionally evaluate an expected docket ID to flag publishing errors or mismatches. You can use the returned docket and document identifiers to query full docket details, document metadata, or public comments.

### Use cases

- Find authoritative Regulations.gov docket IDs starting only from a Federal Register citation.
- Verify whether a docket ID printed in the Federal Register text matches the actual docket on Regulations.gov.
- Retrieve document identifiers and public comment deadlines for proposed rules or notices.
- Map Federal Register publication numbers to Regulations.gov documents before fetching public submissions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/regulations/federal-register-lookup" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"fr_doc_num": "2024-31227"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `expected_docket_id` | string | No | Docket id you expect (as printed in the FR document); compared with what regulations.gov returns. Pattern: ^[A-Za-z0-9][A-Za-z0-9_.-]{1,79}$. |
| `fr_doc_num` | string | Yes | Federal Register document number, e.g. `2024-31227`. Pattern: ^[A-Za-z0-9]{1,4}-[0-9]{1,7}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "docket_id_mismatch": null,
  "docket_ids": [
    "EPA-HQ-OAR-2024-0358"
  ],
  "documents": [
    {
      "agency_id": "EPA",
      "comment_end_date": "2025-03-04T04:59:59Z",
      "docket_id": "EPA-HQ-OAR-2024-0358",
      "document_id": "EPA-HQ-OAR-2024-0358-0001",
      "document_type": "Proposed Rule",
      "object_id": "09000064868c0258",
      "posted_date": "2025-01-15T05:00:00Z",
      "title": "Standards of Performance for New, Reconstructed, and Modified Sources and Emissions Guidelines for Existing Sources: Oil and Natural Gas Sector Climate Review",
      "url": "https://www.regulations.gov/document/EPA-HQ-OAR-2024-0358-0001"
    }
  ],
  "expected_docket_id": null,
  "fr_doc_num": "2024-31227",
  "match_count": 1,
  "observed_at_ms": 1798473455778
}
```

### Response fields

| Field | Meaning |
|---|---|
| `fr_doc_num` | The Federal Register document number queried, formatted as year and sequence number (such as '2024-31227'). |
| `expected_docket_id` | The docket identifier provided in the request to compare against official records, or null if not specified. |
| `docket_id_mismatch` | Indicates whether the official docket differs from the requested expected_docket_id, or null when no expected ID is provided. |
| `docket_ids[]` | Array of Regulations.gov docket identifier strings linked to the Federal Register document. |
| `match_count` | The total number of Regulations.gov documents matching the Federal Register document number. |
| `documents[].document_id` | The unique Regulations.gov document identifier string. |
| `documents[].document_type` | The filing classification of the record, such as 'Proposed Rule' or 'Notice'. |
| `documents[].posted_date` | The date and time the document was posted to Regulations.gov, in ISO 8601 UTC format. |
| `documents[].comment_end_date` | The closing date and time for public comment submissions, in ISO 8601 UTC format. |
| `observed_at_ms` | The Unix timestamp in milliseconds when the lookup was processed. |

### Notes

- The 'fr_doc_num' parameter must match the pattern of 1 to 4 alphanumeric characters followed by a hyphen and 1 to 7 digits (e.g., '2024-31227').
- If Regulations.gov has no document registered for the provided number, the request fails with a 'not_found' error.
- Use the returned docket identifier with [regulations/docket](docket.md) or [regulations/comments](comments.md) to inspect docket metadata and fetch submitted public feedback.
- Data comes from Regulations.gov and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/regulations/federal-register-lookup.json`](../../../catalog/models/regulations/federal-register-lookup.json) · Store page: https://www.sandbase.ai/model/regulations/federal-register-lookup
