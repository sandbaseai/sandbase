# StubHub Search API: pricing, parameters and code examples

`stubhub/search` · data API · StubHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Search public StubHub events by keywords such as an artist, team, venue or city.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stubhub/search", "query": "Lakers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stubhub/search', {'query': 'Lakers'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("stubhub/search", {
  "query": "Lakers"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "stubhub/search", sandbase.Params{
	"query": "Lakers",
})
```

Same call via the path form: `POST /v1/api/stubhub/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page.  |
| `query` | string | yes | Query.  |

## Details

Search public StubHub events by keywords such as an artist, team, venue or city. Returns one relevance-ranked page; pass next_page as page. No structured date or location filters.

### When to use

Search public StubHub events by keywords such as an artist, team, venue or city. Returns one relevance-ranked page; pass next_page as page. No structured date or location filters.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/stubhub/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Lakers"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | Page. |
| `query` | string | Yes | Query. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "events": [
    {
      "date_confirmed": true,
      "event_id": 161689735,
      "event_state": 1,
      "formatted_date": "Dec 25",
      "formatted_time": "2:00 PM",
      "has_active_listings": true,
      "name": "Philadelphia 76ers at Los Angeles Lakers",
      "source_url": "https://www.stubhub.com/los-angeles-lakers-los-angeles-tickets-12-25-2026/event/161689735/",
      "starts_at_ms": 1798236000000,
      "time_confirmed": true,
      "utc_offset_ms": -28800000,
      "venue": {
        "city": "Los Angeles",
        "country_code": "US",
        "name": "Crypto.com Arena",
        "region": "CA",
        "venue_id": 1934
      }
    }
  ],
  "next_page": 2,
  "observed_at_ms": 1797168215254,
  "page": 1,
  "page_size": 20,
  "query": "Lakers",
  "source_url": "https://www.stubhub.com/secure/search/?q=Lakers&allowExplore=false",
  "total_count": 491
}
```

### Notes

- Data comes from StubHub through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/stubhub/search.json`](../../../catalog/models/stubhub/search.json) · Store page: https://www.sandbase.ai/model/stubhub/search
