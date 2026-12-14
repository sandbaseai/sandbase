# Claude Help Center Release Notes API: pricing, parameters and code examples

`claude-help/release-notes` · data API · Claude Help Center · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To answer what changed in Claude and when: new features, model launches and plan changes since a date, or the latest release notes.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Returns chronological release notes and changelog entries for Claude products, models, and features starting from April 2026. It supports filtering by date ranges, keyword search, and product tag matching, with optional pagination parameters. All request parameters are optional, and the endpoint defaults to returning the latest entries in English.

### Use cases

- Track new model releases and feature launches added since a specific date.
- Monitor deprecation notices and retirement timelines for specific Claude products.
- Search release history for updates relevant to specific subscription tiers like Enterprise or Team.
- Display a structured feed of recent Claude platform and desktop application changes.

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

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of release note entries returned in the current response page. |
| `total_count` | The total number of entries matching the query parameters. |
| `next_offset` | The offset value to pass into the next request to retrieve the following page of results. |
| `entries[].title` | The headline title of the changelog update. |
| `entries[].date` | The publication date of the entry formatted as an ISO 8601 date string (YYYY-MM-DD). |
| `entries[].content` | The Markdown-formatted text summary of the update. |
| `entries[].stage` | The release stage of the feature, such as Beta, Generally available, or Deprecated, or null if unspecified. |
| `entries[].products[]` | Claude products associated with the entry, such as Claude, Claude Platform, or Claude Code. |
| `entries[].plans[]` | Subscription plan tiers applicable to the update, such as Individual, Team, or Enterprise. |
| `entries[].url` | The direct web URL to the standalone changelog post on claude.com. |

### Notes

- Date filters `since` and `until` must be formatted as `YYYY-MM-DD` and filter inclusively.
- Pagination is controlled using `limit` (defaulting to 20) and `offset` (defaulting to 0), with `next_offset` indicating the next cursor.
- Changelog entries are exclusively in English; passing alternative `locale` values or localized URLs still returns English content.
- For full Help Center documentation outside the product changelog, use [claude-help/get-article](/apis/claude-help/get-article) or [claude-help/search-articles](/apis/claude-help/search-articles).
- Data comes from Claude Help Center and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-help/release-notes.json`](../../../catalog/models/claude-help/release-notes.json) · Store page: https://www.sandbase.ai/model/claude-help/release-notes
