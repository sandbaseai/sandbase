# Upspring Advertisers Request API: pricing, parameters and code examples

`upspring/advertisers-request` · data API · Upspring · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.001 per call · **Modes:** sync

Use when advertisers/brief answers not found or status unavailable for an advertiser id you know exists: asks Upspring to source it, then poll advertisers/brief.

## Pricing

- **$0.001 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upspring/advertisers-request", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upspring/advertisers-request', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("upspring/advertisers-request", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "upspring/advertisers-request", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/upspring/advertisers-request` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Advertiser id from advertisers/search, advertisers/by-domain or an ad's advertiser.id. It is the brand's Facebook page id.  |

## Details

This API triggers data fulfillment for an advertiser that is missing or unavailable in the existing index. It accepts a brand's Facebook page ID as the target advertiser identifier. Once requested, the platform initiates data collection so the profile can later be fetched.

### Use cases

- Triggering data collection when an advertiser lookup returns an unavailable or not found status.
- Queuing an advertiser for ingestion using a Facebook page ID discovered in an active ad.
- Ensuring an advertiser profile is prepared before polling for brief summary details.
- Submitting unindexed brand profiles identified during domain matching workflows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upspring/advertisers-request" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Advertiser id from advertisers/search, advertisers/by-domain or an ad's advertiser.id. It is the brand's Facebook page id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "6e967a367be85fb941a8d35c5fba7d01b13d823366c2128490e68d5c0fa6c88c",
      "capability": "advertisers/request",
      "error": {
        "code": "not_found",
        "message": "Upspring: no advertiser <id>",
        "status": 404
      },
      "feedbackRef": "aitqEzVyErY",
      "feedbackToken": "v1.WyI2ZTk2N2EzNjdiZTg1ZmI5NDFhOGQzNWM1ZmJhN2QwMWIxM2Q4MjMzNjZjMjEyODQ5MGU2OGQ1YzBmYTZjODhjIiwidXBzcHJpbmciLCJhZHZlcnRpc2Vycy9yZXF1ZXN0IiwxNzk3MTUwNjIwXQ.k-S...",
      "nextStep": {
        "ifNotFound": {
          "call": {
            "capability": "report-missing-data",
            "options": {
              "need": "<exactly what data you needed>",
              "tried": [
                {
                  "input": "<exactly what you asked it>",
                  "outcome": "<what came back, or how it failed>",
                  "used": "<what you used>"
                }
              ]
            },
            "provider": "firecrawl"
          },
          "note": "If you have already tried everything you could to find this data and still could not find it, you can report it with firecrawl/report-missing-data. It is free."
        }
      },
      "provider": "upspring",
      "providerRequestId": "c53fe752-8473-4ffd-b8f2-daa07c34fc31"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing execution logs, provider feedback, and status results for the request. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier assigned to this request transaction. |
| `alexandria[].capability` | The specific capability executed, here designated as advertisers/request. |
| `alexandria[].provider` | Name of the service provider handling the request execution. |
| `alexandria[].providerRequestId` | UUID assigned by the downstream provider for tracking the transaction. |
| `alexandria[].error.code` | Short machine-readable error string indicating why the request was not fulfilled. |
| `alexandria[].error.message` | Human-readable description explaining the error encountered during execution. |
| `alexandria[].error.status` | HTTP status code representing the outcome of the downstream provider call. |

### Notes

- The input id must be a valid Facebook page ID string obtained from ad metadata or domain search endpoints.
- Requests are idempotent, though each uniquely requested advertiser counts toward daily account limits.
- Advertisers can be classified into industry segments defined in [upspring/taxonomy-verticals](/apis/upspring/taxonomy-verticals).
- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/advertisers-request.json`](../../../catalog/models/upspring/advertisers-request.json) · Store page: https://www.sandbase.ai/model/upspring/advertisers-request
