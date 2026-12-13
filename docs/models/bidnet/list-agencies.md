# BidNet List Agencies API: pricing, parameters and code examples

`bidnet/list-agencies` · data API · BidNet Direct · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Enumerate the buyers (school districts, cities, counties, utilities) that post through a state purchasing group.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bidnet/list-agencies", "state_slug": "alaska"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bidnet/list-agencies', {'state_slug': 'alaska'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bidnet/list-agencies", {
  "state_slug": "alaska"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bidnet/list-agencies", sandbase.Params{
	"state_slug": "alaska",
})
```

Same call via the path form: `POST /v1/api/bidnet/list-agencies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `state_slug` | string | yes | State portal path prefix, e.g. `colorado`, `mitn`, `new-york`. Pattern: ^[A-Za-z0-9-]+$.  |

## Details

Participating agencies of a BidNet purchasing group (state portal), from `/{state_slug}/participating-buyers`: organization id, name, agency slug, agency page URL and logo. The page shows 48 tiles; further pages are behind a CSRF-protected POST form and are not fetched, so `page_count` > 1 is reported as partial coverage. Slugs are the state portal path prefixes (`colorado`, `mitn`, `new-york`, ...). An unknown slug is `not_found`.

### When to use

Enumerate the buyers (school districts, cities, counties, utilities) that post through a state purchasing group.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bidnet/list-agencies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"state_slug": "alaska"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `state_slug` | string | Yes | State portal path prefix, e.g. `colorado`, `mitn`, `new-york`. Pattern: ^[A-Za-z0-9-]+$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "agencies": [
    {
      "agency_slug": "fairbanksnorthstarborough",
      "logo_url": "https://www.bidnetdirect.com/public/organizations/851919055/logofile/normal/851898359",
      "name": "Fairbanks North Star Borough",
      "organization_id": "851919055",
      "state_slug": "alaska",
      "url": "https://www.bidnetdirect.com/alaska/fairbanksnorthstarborough"
    }
  ],
  "count": 2,
  "observed_at_ms": 1791631975351,
  "page_count": 1,
  "purchasing_group": "Participating Local Government Agencies",
  "purchasing_group_id": "845217101",
  "source_url": "https://www.bidnetdirect.com/alaska/participating-buyers",
  "state_slug": "alaska"
}
```

### Notes

- Data comes from BidNet through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bidnet/list-agencies.json`](../../../catalog/models/bidnet/list-agencies.json) · Store page: https://www.sandbase.ai/model/bidnet/list-agencies
