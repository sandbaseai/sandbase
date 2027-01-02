# Federal Register Document Text API: pricing, parameters and code examples

`federalregister/get-document-text` · data API · Federal Register · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/federal-register.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=federalregister%2Fget-document-text#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Reading the body of a rule or notice (requirements, deadlines, addresses) after locating it.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=federalregister%2Fget-document-text#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=federalregister%2Fget-document-text#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "federalregister/get-document-text", "document_number": "97-34224"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('federalregister/get-document-text', {'document_number': '97-34224'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("federalregister/get-document-text", {
  "document_number": "97-34224"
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
	result, err := c.Run(ctx, "federalregister/get-document-text", sandbase.Params{
		"document_number": "97-34224",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/federalregister/get-document-text` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `format` | string |  | `text` (default): plain text; `html`: the body HTML fragment; `xml`: GPO Federal Register XML.  |
| `max_chars` | number |  | Truncate the returned content to this many characters (default 20000).  |
| `document_number` | string | yes | Federal Register document number, e.g. `2026-20660`. Pattern: ^[0-9]{2,4}-[0-9A-Za-z]{1,12}$.  |

## Details

This API retrieves the body text of a published Federal Register document in plain text, HTML fragment, or GPO XML format. It requires a Federal Register document number and accepts optional parameters to adjust the format and character limit.

### Use cases

- Extracting compliance requirements, deadlines, and agency contact details from a published rule.
- Ingesting raw regulatory text into an NLP pipeline or search index.
- Rendering body HTML fragments of proposed rules directly within an application interface.
- Previewing opening sections of large notices by setting a low character cutoff.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/federalregister/get-document-text" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"document_number": "2026-20660"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `document_number` | string | Yes | Federal Register document number, e.g. `2026-20660`. Pattern: ^[0-9]{2,4}-[0-9A-Za-z]{1,12}$. |
| `format` | string | No | `text` (default): plain text; `html`: the body HTML fragment; `xml`: GPO Federal Register XML. |
| `max_chars` | number | No | Truncate the returned content to this many characters (default 20000). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "content": "\n[Federal Register Volume 91, Number 194 (Thursday, October 8, 2026)]\n[Proposed Rules]\n[Pages 64566-64600]\nFrom the Federal Register Online via the Governmen...",
  "document_number": "2026-20660",
  "format": "text",
  "html_url": "https://www.federalregister.gov/documents/2026/10/08/2026-20660/optional-practical-training-fees",
  "observed_at_ms": 1798437645714,
  "publication_date": "2026-10-08",
  "source_url": "https://www.federalregister.gov/documents/full_text/text/2026/10/08/2026-20660.txt",
  "title": "Optional Practical Training Fees",
  "total_chars": 197875,
  "truncated": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `content` | The body content of the document in the requested text, HTML, or XML format. |
| `document_number` | The unique Federal Register document identifier. |
| `format` | The format returned in the content field, such as text, html, or xml. |
| `html_url` | The URL to the document's web page on federalregister.gov. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the response was generated. |
| `publication_date` | The official publication date formatted as YYYY-MM-DD. |
| `source_url` | The URL to the raw source file used for the document body. |
| `title` | The official title of the document. |
| `total_chars` | The total number of characters in the complete document body prior to truncation. |
| `truncated` | True if the returned content was cut off by the max_chars parameter, otherwise false. |

### Notes

- The document_number parameter must follow the standard Federal Register pattern (e.g., 2026-20660).
- Results default to plain text and are capped at 20,000 characters unless max_chars and format are specified.
- To find document numbers by topic or date before reading their text, query [federalregister/search-documents](search-documents.md).
- To retrieve document metadata like docket numbers, agency IDs, and page ranges without the full body text, use [federalregister/get-document](get-document.md).
- Data comes from Federal Register and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/federalregister/get-document-text.json`](../../../catalog/models/federalregister/get-document-text.json) · Store page: https://www.sandbase.ai/model/federalregister/get-document-text
