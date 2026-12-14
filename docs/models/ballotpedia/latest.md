# Ballotpedia Latest API: pricing, parameters and code examples

`ballotpedia/latest` · data API · Ballotpedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Polling Ballotpedia for new election coverage around the 2026 midterms: results reports, battleground and race analysis, ballot measure news.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ballotpedia/latest"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ballotpedia/latest', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ballotpedia/latest", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ballotpedia/latest", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/ballotpedia/latest` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum items (1-100).  |
| `since` | string |  | RFC 3339 date-time; return only items with publishedAt at or after it.  |
| `filter` | string |  | One Ballotpedia News section (WordPress category). Omit for every section with the per-section cap. "2026-elections": 2026 election coverage; "ballot-measures": ballot measure news; "breaking-news"; "on-the-ballot":…  |
| `publishedSince` | string |  | Alias of since. When both are given the later instant applies.  |

## Details

This API returns the newest articles published across Ballotpedia News, covering election updates, policy analysis, and political newsletters. Requests accept optional parameters to filter by news category, limit the return count up to 100 items, or restrict results to articles published after a specified timestamp. By default, unfiltered queries cap the share of articles from any single section to ensure diverse topic coverage.

### Use cases

- Polling for newly published 2026 election race analysis and results coverage.
- Monitoring updates and reporting on state and local ballot measures.
- Aggregating Ballotpedia newsletters like the Daily Brew into an internal reading digest.
- Tracking breaking government and political news filtered by federal, state, or local category.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ballotpedia/latest" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `filter` | string | No | One Ballotpedia News section (WordPress category). Omit for every section with the per-section cap. "2026-elections": 2026 election coverage; "ballot-measures": ballot measure news; "breaking-news"; "on-the-ballot": the On the Ballot series; "federal", "state", "local": government and politics by level; "newsletters": the Daily Brew and other newsletters. A filtered call has no per-section cap. |
| `limit` | number | No | Maximum items (1-100). |
| `publishedSince` | string | No | Alias of since. When both are given the later instant applies. |
| `since` | string | No | RFC 3339 date-time; return only items with publishedAt at or after it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "items": [
    {
      "category": "2026-elections",
      "publishedAt": "2026-12-11T23:20:28Z",
      "source": "ballotpedia",
      "title": "An average of 90% of incumbents nationwide won re-election on Nov. 3",
      "url": "https://news.ballotpedia.org/2026/12/11/an-average-of-90-of-incumbents-nationwide-won-re-election-on-nov-3/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `items` | List of the newest published articles matching the query parameters. |
| `items[].category` | The Ballotpedia News section assigned to the post, such as 2026-elections, state, or newsletters. |
| `items[].publishedAt` | The publication timestamp in RFC 3339 UTC format, precise to the second. |
| `items[].source` | The publisher identifier, which is fixed to ballotpedia. |
| `items[].title` | The headline of the article or newsletter issue. |
| `items[].url` | The canonical URL pointing directly to the article on news.ballotpedia.org. |

### Notes

- The limit parameter accepts values from 1 to 100; in unfiltered requests, no single section contributes more than one-third of the limit (minimum 5).
- Timestamps passed to since or publishedSince must be RFC 3339 strings; if no items exist after that instant, items returns an empty list.
- For structured voter initiative and referendum data instead of news reports, use [ballotpedia/ballot-measure-details](/apis/ballotpedia/ballot-measure-details).
- Data comes from Ballotpedia and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ballotpedia/latest.json`](../../../catalog/models/ballotpedia/latest.json) · Store page: https://www.sandbase.ai/model/ballotpedia/latest
