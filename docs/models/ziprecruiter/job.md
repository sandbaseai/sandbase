# ZipRecruiter Job API: pricing, parameters and code examples

`ziprecruiter/job` · data API · ZipRecruiter · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After search_jobs or company_jobs, with a card's url.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ziprecruiter/job", "url": "https://www.ziprecruiter.com/c/YO-AI-Labs/Job/Video-Recorder-Remote/-in-Austin,TX?jid=d3beefb5d4f1b7ff"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ziprecruiter/job', {'url': 'https://www.ziprecruiter.com/c/YO-AI-Labs/Job/Video-Recorder-Remote/-in-Austin,TX?jid=d3beefb5d4f1b7ff'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ziprecruiter/job", {
  "url": "https://www.ziprecruiter.com/c/YO-AI-Labs/Job/Video-Recorder-Remote/-in-Austin,TX?jid=d3beefb5d4f1b7ff"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ziprecruiter/job", sandbase.Params{
	"url": "https://www.ziprecruiter.com/c/YO-AI-Labs/Job/Video-Recorder-Remote/-in-Austin,TX?jid=d3beefb5d4f1b7ff",
})
```

Same call via the path form: `POST /v1/api/ziprecruiter/job` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | ZipRecruiter job detail URL: https://www.ziprecruiter.com/c/<Company>/Job/<Title>/-in-<City>,<ST>?jid=<16 hex>.  |

## Details

One ZipRecruiter job posting from its detail page (/c/<Company>/Job/<Title>/-in-<City>,<ST>?jid=...): title, employer (name, ids, website, size, HQ, industries), location, salary range, employment/location types, benefits, active flag, posting and expiry dates, O*NET occupational category, full HTML description and apply routing, combining the page's JobPosting JSON-LD with its job details payload.

### When to use

After search_jobs or company_jobs, with a card's url. Any pasted ziprecruiter.com /c/.../Job/... URL with a jid works.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ziprecruiter/job" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.ziprecruiter.com/c/YO-AI-Labs/Job/Video-Recorder-Remote/-in-Austin,TX?jid=d3beefb5d4f1b7ff"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | ZipRecruiter job detail URL: https://www.ziprecruiter.com/c/<Company>/Job/<Title>/-in-<City>,<ST>?jid=<16 hex>. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "apply": {
    "destination": "EXTERNAL",
    "direct_apply": null,
    "type": "OPEN_EXTERNAL"
  },
  "benefits": [
    "medical"
  ],
  "company": {
    "hiring_company_id": null,
    "hq_location": null,
    "industries": [],
    "logo_url": "https://www.ziprecruiter.com/svc/fotomat/public-nosensitive-ziprecruiter-logos/company/4d9db335.png",
    "name": "Cognizant Technology Solutions",
    "size": null,
    "url": "https://www.ziprecruiter.com/co/Cognizant-Technology-Solutions/Jobs",
    "uuid": "ACSzdlPeQ0+8mklKYToo5jeL77E=",
    "website": null
  },
  "date_posted": "2026-10-05T00:00:00Z",
  "description_html": "Cognizant (NASDAQ: CTSH) is a leading provider of information technology, consulting, and business process outsourcing services, dedicated to helping the wor...",
  "employment_types": [
    "full_time"
  ],
  "industry": "Technology",
  "is_active": true,
  "jid": "3e027c01fe629570",
  "listing_key": "35Az8K8CuK93lGyzOwwi9Q",
  "location": {
    "city": "Austin",
    "country_code": "US",
    "display_name": "Austin, TX US",
    "state_code": "TX"
  },
  "location_type": null,
  "location_types": [
    "in_person"
  ],
  "observed_at_ms": 1789477200000,
  "occupational_category": "15-1132.00: Software Developers, Applications",
  "pay": {
    "currency": "USD",
    "interval": "year",
    "max": 95000,
    "max_annual": 95000,
    "min": 90000,
    "min_annual": 90000,
    "source": "parsed",
    "text": "$90K - $95K/yr"
  },
  "posted_at_utc": "2026-10-05T00:00:00Z",
  "title": "SR Software Engineer- onsite",
  "url": "https://www.ziprecruiter.com/c/Cognizant-Technology-Solutions/Job/SR-Software-Engineer-onsite/-in-Austin,TX?jid=3e027c01fe629570",
  "valid_through": "2026-11-07"
}
```

### Notes

- Data comes from ZipRecruiter and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ziprecruiter/job.json`](../../../catalog/models/ziprecruiter/job.json) · Store page: https://www.sandbase.ai/model/ziprecruiter/job
