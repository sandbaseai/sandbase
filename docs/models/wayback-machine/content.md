# Wayback Machine Content API: pricing, parameters and code examples

`wayback-machine/content` · data API · Internet Archive · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Retrieve readable static text and title from an exact archived HTML capture, or the verbatim text of a plain-text, XML/RSS or JSON capture, in any declared charset.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wayback-machine/content", "timestamp": "20240413234824", "url": "https://www.firecrawl.dev/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wayback-machine/content', {'timestamp': '20240413234824', 'url': 'https://www.firecrawl.dev/'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("wayback-machine/content", {
  "timestamp": "20240413234824",
  "url": "https://www.firecrawl.dev/"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "wayback-machine/content", sandbase.Params{
	"timestamp": "20240413234824",
	"url": "https://www.firecrawl.dev/",
})
```

Same call via the path form: `POST /v1/api/wayback-machine/content` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Url.  |
| `timestamp` | string | yes | Pattern: ^[0-9]{14}$.  |

## Details

The Wayback Machine Content API extracts readable static text and titles from archived web page snapshots, as well as raw text from plain-text, XML, and JSON captures. It requires a target URL and an exact 14-digit archive timestamp. The API resolves archive redirects and returns the parsed textual content without executing JavaScript or loading external assets.

### Use cases

- Extract historical article bodies and headlines from archived news snapshots for textual analysis.
- Monitor past changes to product descriptions or terms of service pages over specific historical dates.
- Inspect the static state of historical XML or JSON data feeds for compliance and auditing.
- Ingest plain-text snapshots from defunct or migrated websites for archival research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wayback-machine/content" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"timestamp": "20240413234824", "url": "https://www.firecrawl.dev/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `timestamp` | string | Yes | Pattern: ^[0-9]{14}$. |
| `url` | string | Yes | Url. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "actual_timestamp": "20240413234824",
  "archive_url": "https://web.archive.org/web/20240413234824id_/https://www.firecrawl.dev/",
  "content_type": "text/html",
  "exact_timestamp_match": true,
  "original_url": "https://www.firecrawl.dev/",
  "requested_timestamp": "20240413234824",
  "text": "Skip to content\n🔥\nFireCrawl\nPlayground\nPricing\nLog In\nLog In\nSign Up\nNew message in: #coach-gtm\n@CoachGTM: Your meeting prep for Pied Piper < > WindFlow Dyna...",
  "title": "Home - FireCrawl",
  "url": "https://www.firecrawl.dev/"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `actual_timestamp` | The 14-digit timestamp (in YYYYMMDDhhmmss format) of the capture actually retrieved after resolving redirects. |
| `archive_url` | The direct Wayback Machine URL linking to the raw archived snapshot. |
| `content_type` | The MIME type of the archived capture, such as text/html or application/json. |
| `exact_timestamp_match` | A boolean indicating whether the retrieved snapshot timestamp matches the requested timestamp precisely. |
| `original_url` | The original URL specified in the API request. |
| `requested_timestamp` | The 14-digit timestamp provided in the request body. |
| `text` | The extracted readable plain text from HTML captures, or verbatim text for JSON, XML, and plain-text files. |
| `title` | The content of the HTML title tag extracted from the archived page. |
| `url` | The final target URL of the snapshot after any archive-level redirects. |

### Notes

- The timestamp parameter must be a 14-digit string in YYYYMMDDhhmmss format; use [wayback-machine/history](/apis/wayback-machine/history) or [wayback-machine/oldest](/apis/wayback-machine/oldest) to find valid timestamps.
- The API does not execute JavaScript or load external media assets, and responses are subject to a maximum payload size of 2 MiB.
- Binary file types, such as PDFs or executable files, are unsupported and rejected as invalid input.
- Data comes from Wayback Machine and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wayback-machine/content.json`](../../../catalog/models/wayback-machine/content.json) · Store page: https://www.sandbase.ai/model/wayback-machine/content
