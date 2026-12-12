# Similarweb Outgoing Referrals API: pricing, parameters and code examples

`similarweb/outgoing-referrals` · data API · Similarweb · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.3 per call · **Modes:** sync

Get the websites a site's visitors go to next, with visits, share and change for each destination.

## Pricing

- Depends on parameters (`params.limit`).

Formula: `0.3 * Math.max(1.0, Math.min(20.0, (output.data?.data != nil ? len(output.data.data) : (params.limit ?? 20)) * 1.0))`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "similarweb/outgoing-referrals", "domain": "cnn.com", "start_date": "2026-11", "end_date": "2026-11", "limit": 5}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('similarweb/outgoing-referrals', {'domain': 'cnn.com', 'start_date': '2026-11', 'end_date': '2026-11', 'limit': 5})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("similarweb/outgoing-referrals", {
  "domain": "cnn.com",
  "start_date": "2026-11",
  "end_date": "2026-11",
  "limit": 5
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "similarweb/outgoing-referrals", sandbase.Params{
	"domain": "cnn.com",
	"start_date": "2026-11",
	"end_date": "2026-11",
	"limit": 5,
})
```

Same call via the path form: `POST /v1/api/similarweb/outgoing-referrals` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `asc` | boolean |  | Orders the results by ascending or descending  |
| `sort` | string |  | Selects a specific metric to order results by  |
| `limit` | integer | yes | Maximum records to return. Billing is per record returned, up to 20.  |
| `domain` | string | yes | Enter website of interest, without 'www.' or brackets {}  |
| `offset` | integer |  | Defines the number of results to skip  |
| `country` | string |  | Worldwide data only. one of: `ww`; default `"ww"` |
| `end_date` | string | yes | Same month as start_date, as YYYY-MM.  |
| `start_date` | string | yes | Month to query, as YYYY-MM.  |
| `web_source` | string |  | The device/platform the traffic is coming from one of: `desktop`, `mobile_web`, `total`; default `"total"` |
| `granularity` | string |  | Time granularity for the returned values one of: `monthly`; default `"monthly"` |
| `main_domain_only` | boolean |  | True' will include only the main domain, 'false' will include subdomains. Default is 'false' default `true` |

## Details

Returns the websites that visitors go to after leaving a given domain, with each destination's share of outgoing traffic and its change from the prior period. You send a `domain`, one month as `start_date` and `end_date`, and a `limit`.

### Use cases

- See which sites a competitor's visitors move on to.
- Find partner, affiliate or marketplace sites that receive a site's outgoing clicks.
- Track whether outgoing traffic to a destination grew or fell month over month.
- Compare desktop and mobile web behaviour by setting `web_source`.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/similarweb/outgoing-referrals" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"domain": "cnn.com", "start_date": "2026-11", "end_date": "2026-11", "limit": 3}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `domain` | string | Yes | Enter website of interest, without 'www.' or brackets {} |
| `start_date` | string | Yes | Month to query, as YYYY-MM. |
| `end_date` | string | Yes | Same month as start_date, as YYYY-MM. |
| `limit` | integer | Yes | Maximum records to return. Billing is per record returned, up to 20. |
| `offset` | integer | No | Defines the number of results to skip |
| `web_source` | string | No | The device/platform the traffic is coming from Defaults to `total`. |
| `main_domain_only` | boolean | No | True' will include only the main domain, 'false' will include subdomains. Default is 'false' Defaults to `true`. |
| `granularity` | string | No | Time granularity for the returned values Defaults to `monthly`. |
| `country` | string | No | Worldwide data only. Defaults to `ww`. |
| `sort` | string | No | Selects a specific metric to order results by |
| `asc` | boolean | No | Orders the results by ascending or descending |

### Example response

Real response for the request above, trimmed: lists keep their first item.

```json
{
  "data": [
    {
      "change": 0,
      "domain": "share.google",
      "share": 0.10396282560579716
    }
  ],
  "meta": {
    "category": "News_and_Media",
    "category_ranking": 12,
    "global_ranking": 122,
    "last_updated": "2026-11-30",
    "main_domain_total_count": 935,
    "query": {
      "asc": null,
      "limit": 3,
      "offset": 0,
      "sort": null
    },
    "request": {
      "country": "ww",
      "domain": "cnn.com",
      "end_date": "2026-11-30",
      "format": "json",
      "granularity": "monthly",
      "main_domain_only": true,
      "start_date": "2026-11-01",
      "web_source": "total"
    },
    "status": "success",
    "total_count": 1000,
    "visits": 11274049
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].domain` | Destination website the visitors went to. |
| `data[].share` | Fraction of the site's outgoing traffic sent to this destination. `0.10` means about 10 percent. |
| `data[].change` | Change in share from the prior period. `0.60` means up 60 percent; `0` means no change or no prior data. |
| `meta.visits` | Total visits to the queried domain in the month. |
| `meta.total_count` | Number of destinations available before `limit` is applied. |
| `meta.global_ranking / meta.category / meta.category_ranking` | The queried domain's global rank, its Similarweb category and its rank in that category. |
| `meta.request` | The parameters the call applied, with the month expanded to full dates. |

### Notes

- Query one month at a time: `start_date` and `end_date` must be the same month. Data for a month is published by the 10th of the following month.
- Pass the domain only. Leave out `www.`, the scheme and any path.
- Use `limit` and `offset` to page through results.

### Pricing

$0.30 per destination returned, up to 20 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/similarweb/outgoing-referrals.json`](../../../catalog/models/similarweb/outgoing-referrals.json) · Store page: https://www.sandbase.ai/model/similarweb/outgoing-referrals
