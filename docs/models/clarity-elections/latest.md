# Clarity Elections Latest API: pricing, parameters and code examples

`clarity-elections/latest` · data API · Clarity Elections · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.002 per call · **Modes:** sync

Polling official election-night results pages for updates: Iowa and Colorado statewide by default (open 2026 Senate and governor seats in Iowa, open governor seat and CO-08 in Colorado), or one county site through…

## Pricing

- **$0.002 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "clarity-elections/latest"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('clarity-elections/latest', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("clarity-elections/latest", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "clarity-elections/latest", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/clarity-elections/latest` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum items (1-100).  |
| `since` | string |  | RFC 3339 date-time; return only items with publishedAt at or after it.  |
| `filter` | string |  | One Clarity site path instead of the default Iowa and Colorado statewide sites: a state code (IA, CO) or STATE/County as the site writes it (case-sensitive county; a space in a county name becomes an underscore, and…  |
| `publishedSince` | string |  | Alias of since. When both are given the later instant applies.  |

## Details

Results pages of Clarity ENR sites in the shared latest-feed shape used by the news and wire programs: url (the election's or county's results page), publishedAt (RFC 3339 UTC), title, source "clarityelections" and category (state or county), newest first and de-duplicated by url. Each listed election is one item; the newest election of the site is stamped with its latest upload, and on a state site each participating county becomes its own item stamped with that county's last upload, so on election night every county upload surfaces. Older elections are stamped with their election date (midnight UTC). Page metadata only: no vote counts. since (or its alias publishedSince) keeps only items at or after that instant; nothing new is an empty list, not an error.

### When to use

Polling official election-night results pages for updates: Iowa and Colorado statewide by default (open 2026 Senate and governor seats in Iowa, open governor seat and CO-08 in Colorado), or one county site through filter. For the contests and votes of a page pass its url to get_results.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/clarity-elections/latest" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `filter` | string | No | One Clarity site path instead of the default Iowa and Colorado statewide sites: a state code (IA, CO) or STATE/County as the site writes it (case-sensitive county; a space in a county name becomes an underscore, and one leading or trailing slash is ignored). Sites with 2026 general elections or competitive 2026 races, probed 2026-10-28: OH/Hamilton (OH-01, Ohio Senate and governor), MI/Ottawa and MI/Grand_Traverse (Michigan Senate and governor), PA/Beaver, NE/Sarpy (NE-02), CO/Adams (CO-08), NJ/Somerset (NJ-07), NJ/Passaic (NJ-09), NJ/Cumberland (NJ-02), NJ/Essex, NJ/Ocean, TX/Denton, TX/Travis, TX/Dallas, TX/Williamson, IL/DuPage, IA/Linn, GA/Cobb. A path with no Clarity site answers not_found. Pattern: ^\s*/?[A-Za-z]{2}(/[A-Za-z0-9_.'-]([A-Za-z0-9_.' -]{0,58}[A-Za-z0-9_.'-])?)?/?\s*$. |
| `limit` | number | No | Maximum items (1-100). |
| `publishedSince` | string | No | Alias of since. When both are given the later instant applies. |
| `since` | string | No | RFC 3339 date-time; return only items with publishedAt at or after it. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "items": [
    {
      "category": "state",
      "publishedAt": "2026-11-03T16:51:43Z",
      "source": "clarityelections",
      "title": "Iowa: 2026 General Election results",
      "url": "https://results.enr.clarityelections.com/IA/127077/"
    }
  ]
}
```

### Notes

- Data comes from Clarity Elections through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/clarity-elections/latest.json`](../../../catalog/models/clarity-elections/latest.json) · Store page: https://www.sandbase.ai/model/clarity-elections/latest
