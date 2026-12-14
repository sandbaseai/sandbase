# Upspring Advertisers Request API: pricing, parameters and code examples

`upspring/advertisers-request` · data API · Upspring · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.001 per call · **Modes:** sync

Use when advertisers/brief answers not found or status unavailable for an advertiser id you know exists: asks Upspring to source it, then poll advertisers/brief.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upspring/advertisers-request", "id": "101077004856501"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upspring/advertisers-request', {'id': '101077004856501'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("upspring/advertisers-request", {
  "id": "101077004856501"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "upspring/advertisers-request", sandbase.Params{
	"id": "101077004856501",
})
```

Same call via the path form: `POST /v1/api/upspring/advertisers-request` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Advertiser id from advertisers/search, advertisers/by-domain or an ad's advertiser.id. It is the brand's Facebook page id.  |

## Details

This API triggers data ingestion for an advertiser using their Facebook page ID. It returns status information indicating whether the profile is already available or currently being collected. Use this endpoint when an advertiser ID is known but brief or breakdown data is not yet found.

### Use cases

- Queueing a brand profile for ingestion after a search fails to locate an existing brief record.
- Checking if an advertiser ID is already indexed and ready for analytical queries.
- Triggering profile processing for an advertiser ID identified within an ad creative payload.
- Confirming profile availability before scheduling downstream batch retrieval workflows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upspring/advertisers-request" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "101077004856501"}'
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
  "data": {
    "id": "101077004856501",
    "status": "ready"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data` | The root object containing the advertiser request status and metadata. |
| `data.id` | The advertiser identifier, represented as the brand's Facebook page ID string. |
| `data.status` | The fulfillment status of the advertiser, returning 'ready' if already present or 'pending' if being processed. |

### Notes

- Requires an `id` string matching an advertiser's Facebook page ID, which can be retrieved from [upspring/advertisers-search](/apis/upspring/advertisers-search) or [upspring/advertisers-by-domain](/apis/upspring/advertisers-by-domain).
- Calls are idempotent, but requesting an advertiser that has not been indexed previously consumes one unit of your daily sourcing limit.
- If the response status is 'pending', poll [upspring/advertisers-brief](/apis/upspring/advertisers-brief) until data collection completes.
- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/advertisers-request.json`](../../../catalog/models/upspring/advertisers-request.json) · Store page: https://www.sandbase.ai/model/upspring/advertisers-request
