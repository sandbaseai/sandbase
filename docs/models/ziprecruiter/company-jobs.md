# ZipRecruiter Company Jobs API: pricing, parameters and code examples

`ziprecruiter/company-jobs` · data API · ZipRecruiter · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After search_jobs, with the company slug from a card's company_url (e.g.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ziprecruiter/company-jobs", "company_slug": "YO-AI-Labs", "location": "Austin, TX"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ziprecruiter/company-jobs', {'company_slug': 'YO-AI-Labs', 'location': 'Austin, TX'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ziprecruiter/company-jobs", {
  "company_slug": "YO-AI-Labs",
  "location": "Austin, TX"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ziprecruiter/company-jobs", sandbase.Params{
	"company_slug": "YO-AI-Labs",
	"location": "Austin, TX",
})
```

Same call via the path form: `POST /v1/api/ziprecruiter/company-jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `location` | string | yes | US city and two-letter state, "City, ST".  |
| `company_slug` | string | yes | Company slug as it appears in /co/<slug>/Jobs, e.g. YO-AI-Labs. Pattern: ^[A-Za-z0-9][A-Za-z0-9._()'&,-]*$.  |
| `radius_miles` | number |  | Search radius around the city in miles (site default 25).  |

## Details

Open jobs of one employer on ZipRecruiter near a US city, one page of up to 20 job cards from the public /co/<Company-Slug>/Jobs/-in-<City>,<ST> page (same card shape as search_jobs), with the site's total count for the company.

### When to use

After search_jobs, with the company slug from a card's company_url (e.g. YO-AI-Labs from /co/YO-AI-Labs/Jobs) and a city.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ziprecruiter/company-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_slug": "YO-AI-Labs", "location": "Austin, TX"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_slug` | string | Yes | Company slug as it appears in /co/<slug>/Jobs, e.g. YO-AI-Labs. Pattern: ^[A-Za-z0-9][A-Za-z0-9._()'&,-]*$. |
| `location` | string | Yes | US city and two-letter state, "City, ST". |
| `radius_miles` | number | No | Search radius around the city in miles (site default 25). |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "company": {
    "name": "Yo Ai Labs",
    "slug": "YO-AI-Labs",
    "uuid": "uYYdRDSTxdPeVltN904h8nYLw/o="
  },
  "jobs": [
    {
      "benefits": [],
      "company": {
        "hiring_company_id": "5d34adfe",
        "name": "YO AI Labs",
        "uuid": "uYYdRDSTxdPeVltN904h8nYLw/o="
      },
      "company_url": "https://www.ziprecruiter.com/co/YO-AI-Labs/Jobs",
      "employment_types": [
        "full_time"
      ],
      "is_new": true,
      "jid": "d3beefb5d4f1b7ff",
      "listing_key": "ZZWXaTxKvdxqXhLLWq5Wig",
      "location": {
        "city": "Austin",
        "country_code": "US",
        "display_name": "Austin, TX US",
        "state_code": "TX"
      },
      "location_types": [
        "remote"
      ],
      "pay": {
        "currency": "USD",
        "interval": "hour",
        "max": 17,
        "max_annual": 34000,
        "min": 10,
        "min_annual": 20000,
        "source": "provided",
        "text": "$10 - $17/hr"
      },
      "posted_at_utc": "2026-09-18T09:39:47Z",
      "short_description": "The collected data will support AI and machine-learning projects. Key Responsibilities * Record first-person video footage of everyday activities using a sma...",
      "title": "Video Recorder - Remote",
      "updated_at": "2026-09-19T18:31:40.803690792Z",
      "url": "https://www.ziprecruiter.com/c/YO-AI-Labs/Job/Video-Recorder-Remote/-in-Austin,TX?jid=d3beefb5d4f1b7ff"
    }
  ],
  "location": "Austin, TX",
  "observed_at_ms": 1789907492010,
  "radius_miles": 25,
  "source_url": "https://www.ziprecruiter.com/co/YO-AI-Labs/Jobs/-in-Austin,TX?uuid=&radius=25",
  "total_listings": 235
}
```

### Notes

- Data comes from ZipRecruiter and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ziprecruiter/company-jobs.json`](../../../catalog/models/ziprecruiter/company-jobs.json) · Store page: https://www.sandbase.ai/model/ziprecruiter/company-jobs
