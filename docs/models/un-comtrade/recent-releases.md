# UN Comtrade Recent Releases API: pricing, parameters and code examples

`un-comtrade/recent-releases` · data API · UN Comtrade · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

What was published or revised in the last days, or whether a given country's new annual or monthly data has landed.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "un-comtrade/recent-releases"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('un-comtrade/recent-releases', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("un-comtrade/recent-releases", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "un-comtrade/recent-releases", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/un-comtrade/recent-releases` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `reporter_code` | string |  | Keep only releases of this UN M49 reporter code. Pattern: ^\d{1,4}$.  |

## Details

This API returns the latest trade dataset releases and revisions published by UN Comtrade, sorted with the newest releases first. It accepts an optional reporter code to narrow the feed to a specific country or territory.

### Use cases

- Monitor whether new monthly or annual trade data has landed for a monitored market.
- Detect dataset revisions that require re-running historical trade analysis pipelines.
- Trigger data ingestion workflows for downstream tools like [un-comtrade/trade-data](/apis/un-comtrade/trade-data).
- Track publication activity across all reporting countries over recent days.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/un-comtrade/recent-releases" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `reporter_code` | string | No | Keep only releases of this UN M49 reporter code. Pattern: ^\d{1,4}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 131,
  "observed_at_ms": 1797167778423,
  "releases": [
    {
      "dataset_desc": "Greece CM 202511",
      "date_release": "2026-12-12T00:00:00",
      "flag_code": "GR",
      "release_type": "revised",
      "reporter_code": 300
    }
  ],
  "source_url": "https://comtradeapi.un.org/public/v1/getComtradeReleases"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of release records returned in the response array. |
| `observed_at_ms` | The Unix epoch timestamp in milliseconds when the release data was fetched. |
| `source_url` | The upstream UN Comtrade endpoint URL from which this release list was retrieved. |
| `releases[]` | A list of recent UN Comtrade dataset publication and revision events. |
| `releases[].dataset_desc` | The text description of the dataset, typically indicating the country name, trade flow type, and period (YYYYMM or YYYY). |
| `releases[].date_release` | The publication or revision date formatted as an ISO 8601 timestamp (YYYY-MM-DDTHH:mm:ss). |
| `releases[].flag_code` | The two-letter ISO country code for the reporting nation. |
| `releases[].release_type` | The category of the release event, such as 'revised' or initial publication. |
| `releases[].reporter_code` | The numerical UN M49 country or area code for the reporting entity. |

### Notes

- The optional `reporter_code` parameter must be a string containing 1 to 4 digits matching a valid UN M49 code.
- Look up valid numerical country codes using [un-comtrade/reference-codes](/apis/un-comtrade/reference-codes) before filtering.
- The endpoint does not support offset or page-based pagination; it returns a fixed snapshot of recent releases.
- Data comes from UN Comtrade and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/un-comtrade/recent-releases.json`](../../../catalog/models/un-comtrade/recent-releases.json) · Store page: https://www.sandbase.ai/model/un-comtrade/recent-releases
