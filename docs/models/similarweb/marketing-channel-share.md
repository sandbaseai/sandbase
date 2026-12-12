# Similarweb Marketing Channel Share API: pricing, parameters and code examples

`similarweb/marketing-channel-share` · data API · Similarweb · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.5 per call · **Modes:** sync

Get the share of a website's visits from each marketing channel (direct, search, social, referrals, mail, display) for one month.

## Pricing

- Depends on parameters (`params.limit`).

Formula: `0.5 * Math.max(1.0, Math.min(20.0, (output.data?.data != nil ? len(output.data.data) : (params.limit ?? 20)) * 1.0))`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "similarweb/marketing-channel-share", "domain": "cnn.com", "start_date": "2026-11", "end_date": "2026-11", "limit": 5}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('similarweb/marketing-channel-share', {'domain': 'cnn.com', 'start_date': '2026-11', 'end_date': '2026-11', 'limit': 5})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("similarweb/marketing-channel-share", {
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
run, err := c.Run(ctx, "similarweb/marketing-channel-share", sandbase.Params{
	"domain": "cnn.com",
	"start_date": "2026-11",
	"end_date": "2026-11",
	"limit": 5,
})
```

Same call via the path form: `POST /v1/api/similarweb/marketing-channel-share` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `asc` | boolean |  | Ascending sort when true.  |
| `sort` | string |  | Response field to sort by.  |
| `limit` | integer | yes | Maximum records to return. Billing is per record returned, up to 20.  |
| `domain` | string | yes | Lowercase bare domain without www. or a URL path.  |
| `offset` | integer |  | Number of records to skip.  |
| `country` | string |  | Worldwide data only. one of: `ww`; default `"ww"` |
| `end_date` | string | yes | Same month as start_date, as YYYY-MM.  |
| `start_date` | string | yes | Month to query, as YYYY-MM.  |
| `web_source` | string |  | Device scope. one of: `desktop`, `mobile_web`, `total`; default `"total"` |
| `granularity` | string |  | Monthly observations. one of: `monthly`; default `"monthly"` |
| `main_domain_only` | boolean |  | Exclude subdomains when true. default `true` |

## Details

Returns how a website's visits split across marketing channels and sources for one month, such as direct, organic search, paid search, social, referrals, mail and display. You send a `domain`, one month as `start_date` and `end_date`, and a `limit`.

### Use cases

- Break down a competitor's traffic mix by channel.
- Check how much of a site's traffic depends on organic search.
- Compare the channel mix of two sites in the same market.
- Track a site's shift from direct to search or social traffic month by month.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/similarweb/marketing-channel-share" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"domain": "cnn.com", "start_date": "2026-11", "end_date": "2026-11", "limit": 3}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `domain` | string | Yes | Lowercase bare domain without www. or a URL path. |
| `start_date` | string | Yes | Month to query, as YYYY-MM. |
| `end_date` | string | Yes | Same month as start_date, as YYYY-MM. |
| `limit` | integer | Yes | Maximum records to return. Billing is per record returned, up to 20. |
| `offset` | integer | No | Number of records to skip. |
| `web_source` | string | No | Device scope. Defaults to `total`. |
| `main_domain_only` | boolean | No | Exclude subdomains when true. Defaults to `true`. |
| `granularity` | string | No | Monthly observations. Defaults to `monthly`. |
| `country` | string | No | Worldwide data only. Defaults to `ww`. |
| `sort` | string | No | Response field to sort by. |
| `asc` | boolean | No | Ascending sort when true. |

### Example response

Real response for the request above, trimmed: lists keep their first item.

```json
{
  "data": [
    {
      "domain": "Direct",
      "share": 0.6504485784212903,
      "source_type": "Direct"
    }
  ],
  "meta": {
    "last_updated": "2026-11-30",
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
      "mtd": false,
      "start_date": "2026-11-01",
      "web_source": "total"
    },
    "status": "success",
    "visits": 244885550
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].source_type` | Channel the traffic belongs to, for example `Direct` or `Search - Organic`. |
| `data[].domain` | Source within the channel, for example `Google Search`. For direct traffic it is `Direct`. |
| `data[].share` | Fraction of the site's visits from this source. `0.65` means about 65 percent. |
| `meta.visits` | Total visits to the queried domain in the month. |
| `meta.request` | The parameters the call applied, with the month expanded to full dates. |

### Notes

- Query one month at a time: `start_date` and `end_date` must be the same month. Data for a month is published by the 10th of the following month.
- Pass the domain only. Leave out `www.`, the scheme and any path.
- Use `limit` and `offset` to page through results.

### Pricing

$0.50 per record returned, up to 20 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/similarweb/marketing-channel-share.json`](../../../catalog/models/similarweb/marketing-channel-share.json) · Store page: https://www.sandbase.ai/model/similarweb/marketing-channel-share
