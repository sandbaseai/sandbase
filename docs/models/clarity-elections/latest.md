# Clarity Elections Latest API: pricing, parameters and code examples

`clarity-elections/latest` · data API · Clarity Elections · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Polling official election-night results pages for updates: Iowa and Colorado statewide by default (open 2026 Senate and governor seats in Iowa, open governor seat and CO-08 in Colorado), or one county site through…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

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

Returns a chronological feed of Clarity ENR election and county results page metadata, sorted newest first and deduplicated by URL. It requires no parameters by default—tracking Iowa and Colorado statewide feeds—but accepts optional filters for specific state or county sites and date-time thresholds. It does not return vote totals or contest counts.

### Use cases

- Detecting when county election offices post new results batches on election night.
- Polling for updates to statewide general election reporting pages across supported states.
- Tracking reporting activity for a specific county by setting the site filter.
- Collecting target results page URLs to pass downstream into vote extraction endpoints.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "items": [
    {
      "category": "state",
      "publishedAt": "2026-12-02T16:28:41Z",
      "source": "clarityelections",
      "title": "Colorado: 2026 General results",
      "url": "https://results.enr.clarityelections.com/CO/127407/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `items[]` | List of election results page metadata entries sorted in reverse chronological order. |
| `items[].category` | Geographic scope of the results page, indicating whether it covers a 'state' or a 'county'. |
| `items[].publishedAt` | RFC 3339 UTC timestamp representing the last upload instant for active elections, or midnight UTC of the election date for older elections. |
| `items[].source` | Identifier of the upstream provider, fixed to 'clarityelections'. |
| `items[].title` | Human-readable label describing the election jurisdiction and race cycle. |
| `items[].url` | Direct URL to the Clarity ENR web results page for the election or county. |

### Notes

- To retrieve actual vote counts and contest breakdowns for an item, pass its `url` to [clarity-elections/get-results](/apis/clarity-elections/get-results).
- Filter by specific jurisdictions using two-letter state codes or `STATE/County` paths (such as `CO/Adams` or `MI/Grand_Traverse`), where county names are case-sensitive and use underscores for spaces.
- The `since` and `publishedSince` parameters filter for items updated on or after the specified RFC 3339 timestamp; queries with no new updates return an empty `items` array rather than an error.
- Page size can be controlled with `limit`, which accepts an integer between 1 and 100.
- Data comes from Clarity Elections and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/clarity-elections/latest.json`](../../../catalog/models/clarity-elections/latest.json) · Store page: https://www.sandbase.ai/model/clarity-elections/latest
