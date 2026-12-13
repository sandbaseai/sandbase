# Wayback Machine Content API: pricing, parameters and code examples

`wayback-machine/content` · data API · Internet Archive · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Retrieve readable static text and title from an exact archived HTML capture, or the verbatim text of a plain-text, XML/RSS or JSON capture, in any declared charset.

## Pricing

- **$0.01 per call** (USD)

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

Retrieve readable static text and title from an exact archived HTML capture, or the verbatim text of a plain-text, XML/RSS or JSON capture, in any declared charset. PDFs and other binary captures are rejected as invalid input. Use a timestamp from history. Reports the actual timestamp and URL after archive-only redirects. Does not execute JavaScript or load assets; maximum response 2 MiB.

### When to use

Retrieve readable static text and title from an exact archived HTML capture, or the verbatim text of a plain-text, XML/RSS or JSON capture, in any declared charset. PDFs and other binary captures are rejected as invalid input. Use a timestamp from history. Reports the actual timestamp and URL after archive-only redirects. Does not execute JavaScript or load assets; maximum response 2 MiB.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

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

### Notes

- Data comes from Wayback Machine through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wayback-machine/content.json`](../../../catalog/models/wayback-machine/content.json) · Store page: https://www.sandbase.ai/model/wayback-machine/content
