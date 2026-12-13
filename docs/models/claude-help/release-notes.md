# Claude Help Center Release Notes API: pricing, parameters and code examples

`claude-help/release-notes` · data API · Claude Help Center · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To answer what changed in Claude and when: new features, model launches and plan changes since a date, or the latest release notes.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-help/release-notes"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('claude-help/release-notes', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("claude-help/release-notes", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "claude-help/release-notes", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/claude-help/release-notes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Case-insensitive text matched against headline and summary.  |
| `url` | string |  | Optionally the pasted Release Notes URL in any locale; entries are English either way. Pattern: ^https?://.  |
| `limit` | number |  | Defaults to 20.  |
| `since` | string |  | Only entries on or after this date, e.g. `2026-09-01`. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `until` | string |  | Only entries on or before this date. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `locale` | string |  | Accepted for compatibility; the changelog is English only, so entries are English in every locale.  |
| `offset` | number |  | Defaults to 0.  |
| `product` | string |  | Case-insensitive text matched against the headline and the product, model, feature, surface and plan tags, e.g. `Claude Code` or `Opus`.  |

## Details

Claude's release notes as dated entries, newest first. support.claude.com's Release Notes article (12138966) now redirects to claude.com/changelog, so entries come from that changelog: ISO date, headline, summary as Markdown, the post URL, its stage (Beta, Generally available, Deprecated) and its product, model, feature, surface and plan tags. Filter by `since`/`until` (inclusive ISO dates), `q` (headline and summary) and `product` (headline or any tag, e.g. `Claude Code`, `Opus`, `Enterprise`); paginated with `limit`/`offset`. The changelog is English only and starts in April 2026; a `locale` or localized URL still returns the English entries.

### When to use

To answer what changed in Claude and when: new features, model launches and plan changes since a date, or the latest release notes. Prefer this over reading the whole release notes page with get_article.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-help/release-notes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Defaults to 20. |
| `locale` | string | No | Accepted for compatibility; the changelog is English only, so entries are English in every locale. |
| `offset` | number | No | Defaults to 0. |
| `product` | string | No | Case-insensitive text matched against the headline and the product, model, feature, surface and plan tags, e.g. `Claude Code` or `Opus`. |
| `q` | string | No | Case-insensitive text matched against headline and summary. |
| `since` | string | No | Only entries on or after this date, e.g. `2026-09-01`. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `until` | string | No | Only entries on or before this date. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `url` | string | No | Optionally the pasted Release Notes URL in any locale; entries are English either way. Pattern: ^https?://. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 20,
  "entries": [
    {
      "anchor": null,
      "content": "Dispatch in Claude Cowork is now retired, and you can still save your Dispatch data from the Claude Desktop app for a limited time.",
      "date": "2026-12-11",
      "date_label": "December 11, 2026",
      "features": [],
      "models": [],
      "plans": [
        "Individual"
      ],
      "products": [
        "Claude"
      ],
      "stage": "Deprecated",
      "surfaces": [
        "Desktop"
      ],
      "title": "Dispatch in Claude Cowork is now retired",
      "url": "https://claude.com/changelog/dispatch-is-now-retired"
    }
  ],
  "locale": "en",
  "next_offset": 20,
  "observed_at_ms": 1797168218536,
  "query": {
    "limit": 20,
    "offset": 0,
    "product": null,
    "q": null,
    "since": null,
    "until": null
  },
  "source_url": "https://claude.com/changelog",
  "title": "Changelog",
  "total_count": 318,
  "updated_at": "2026-12-11",
  "url": "https://claude.com/changelog"
}
```

### Notes

- Data comes from Claude Help Center through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-help/release-notes.json`](../../../catalog/models/claude-help/release-notes.json) · Store page: https://www.sandbase.ai/model/claude-help/release-notes
