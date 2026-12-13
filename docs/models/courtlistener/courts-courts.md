# CourtListener Courts Courts API: pricing, parameters and code examples

`courtlistener/courts-courts` · data API · CourtListener · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

List the courts CourtListener indexes, with their ids for the court filter of the search functions.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "courtlistener/courts-courts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('courtlistener/courts-courts', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("courtlistener/courts-courts", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "courtlistener/courts-courts", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/courtlistener/courts-courts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page.  |
| `in_use` | boolean |  | Only courts CourtListener currently collects; set false to include historical courts.  |
| `jurisdiction` | string |  | Jurisdiction.  |

## Details

List the courts CourtListener indexes, with their ids for the court filter of the search functions. Filter by jurisdiction code (S = state supreme, SA = state appellate, ST = state trial, F = federal appellate, FD = federal district, FB = federal bankruptcy) and page through 20 courts at a time.

### When to use

List the courts CourtListener indexes, with their ids for the court filter of the search functions. Filter by jurisdiction code (S = state supreme, SA = state appellate, ST = state trial, F = federal appellate, FD = federal district, FB = federal bankruptcy) and page through 20 courts at a time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/courtlistener/courts-courts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `in_use` | boolean | No | Only courts CourtListener currently collects; set false to include historical courts. |
| `jurisdiction` | string | No | Jurisdiction. |
| `page` | number | No | Page. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 53,
  "courts": [
    {
      "appeals_to": [],
      "citation_string": "Ala.",
      "court_id": "ala",
      "end_date": null,
      "full_name": "Supreme Court of Alabama",
      "has_opinion_scraper": true,
      "has_oral_argument_scraper": false,
      "in_use": true,
      "jurisdiction": "S",
      "pacer_court_id": null,
      "parent_court": null,
      "short_name": "Supreme Court of Alabama",
      "source_url": "https://www.courtlistener.com/api/rest/v4/courts/ala/",
      "start_date": "1819-01-01",
      "website": "http://judicial.alabama.gov/supreme.cfm"
    }
  ],
  "next_page": 2,
  "observed_at_ms": 1789439918549,
  "previous_page": null,
  "returned": 20,
  "source_url": "https://www.courtlistener.com/api/rest/v4/courts/?jurisdiction=S&in_use=true&format=json"
}
```

### Notes

- Data comes from CourtListener through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/courtlistener/courts-courts.json`](../../../catalog/models/courtlistener/courts-courts.json) · Store page: https://www.sandbase.ai/model/courtlistener/courts-courts
