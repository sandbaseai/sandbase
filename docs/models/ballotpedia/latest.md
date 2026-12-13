# Ballotpedia Latest API: pricing, parameters and code examples

`ballotpedia/latest` · data API · Ballotpedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.002 per call · **Modes:** sync

Polling Ballotpedia for new election coverage around the 2026 midterms: results reports, battleground and race analysis, ballot measure news.

## Pricing

- **$0.002 per call** (USD)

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

The newest Ballotpedia News posts (news.ballotpedia.org: election coverage, 2026 election analysis, ballot measures, federal, state and local politics, the Daily Brew newsletter) in the shared latest-feed shape: canonical url, publishedAt (RFC 3339 UTC, from the post's WordPress date_gmt post instant, to the second), title and source "ballotpedia", plus category, the post's Ballotpedia News section. Newest first and de-duplicated by url. Reads the 100 newest posts of the site or of one section, so at most 100 items come back. Without a filter no section contributes more than a third of limit (at least 5), so the daily newsletter cannot crowd out election coverage. since (or its alias publishedSince) keeps only items published at or after that instant; nothing new since then is an empty list, not an error. The ballotpedia.org wiki itself (results pages such as Election_results,_2026) sits behind an AWS WAF JavaScript challenge and is not read.

### When to use

Polling Ballotpedia for new election coverage around the 2026 midterms: results reports, battleground and race analysis, ballot measure news. filter narrows to one section, e.g. "2026-elections" or "ballot-measures". The url opens the full article.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "items": [
    {
      "category": "newsletters",
      "publishedAt": "2026-10-28T09:30:00Z",
      "source": "ballotpedia",
      "title": "Fifteen of the 100 most populous U.S. cities are holding elections for mayor on Nov. 3",
      "url": "https://news.ballotpedia.org/2026/10/28/fifteen-of-the-100-most-populous-u-s-cities-are-holding-elections-for-mayor-on-nov-3/"
    }
  ]
}
```

### Notes

- Data comes from Ballotpedia through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ballotpedia/latest.json`](../../../catalog/models/ballotpedia/latest.json) · Store page: https://www.sandbase.ai/model/ballotpedia/latest
