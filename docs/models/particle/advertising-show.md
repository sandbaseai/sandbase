# Particle Advertising Show API: pricing, parameters and code examples

`particle/advertising-show` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use for who sponsors a show and how heavily it is monetised.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-show", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-show', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-show", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-show", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-show` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |

## Details

The Particle Advertising Show API returns advertising metrics for a specific podcast show, including aggregate ad counts, read-type breakdowns, and top recurring sponsors. Requests require an `id` parameter specifying a podcast slug, Particle ID, or numeric Apple collection ID. It provides high-level monetization insights for evaluating show sponsorship profiles.

### Use cases

- Assess how heavily an individual podcast monetizes its episodes with ad placements.
- Determine whether a show relies primarily on host-read sponsorships or programmatic dynamic ads.
- Identify the most frequent sponsors associated with a target podcast.
- Evaluate show commercial viability before pitching new advertising campaigns.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-show" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "0d64f755155e8d987b6d7b0a8425afea08372b9c68a7b10a74611ba90219aef5",
      "capability": "advertising/show",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "a5vIMF9JJyu",
      "feedbackToken": "v1.WyIwZDY0Zjc1NTE1NWU4ZDk4N2I2ZDdiMGE4NDI1YWZlYTA4MzcyYjljNjhhN2IxMGE3NDYxMWJhOTAyMTlhZWY1IiwicGFydGljbGUiLCJhZHZlcnRpc2luZy9zaG93IiwxNzk3MTgwOTQ0XQ.Oh7vs_i...",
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
      "provider": "particle",
      "providerRequestId": "57ee5594-406d-4b69-be6a-14553558025f"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier assigned to the capability execution. |
| `alexandria[].capability` | The name of the endpoint capability executed, such as advertising/show. |
| `alexandria[].error.code` | Error code string representing the failure category, such as not_found. |
| `alexandria[].error.message` | Text message describing why the request failed and how to locate a valid ID. |
| `alexandria[].error.status` | HTTP status code representing the error state, such as 404. |
| `alexandria[].feedbackRef` | Short alphanumeric identifier for referencing this execution in feedback reports. |
| `alexandria[].feedbackToken` | Signed token string used to report issues with the request. |
| `alexandria[].provider` | Name of the upstream data engine that fulfilled the request. |
| `alexandria[].providerRequestId` | UUID assigned to track the execution on the underlying provider. |

### Notes

- The `id` parameter accepts an exact podcast slug, Particle ID, or numeric Apple collection ID obtained from [particle/podcasts-search](/apis/particle/podcasts-search); manually constructed slugs return a 404 not_found error.
- For an exhaustive list of all individual advertisers rather than just the top sponsors and summary metrics, use [particle/advertising-show-sponsors](/apis/particle/advertising-show-sponsors).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-show.json`](../../../catalog/models/particle/advertising-show.json) · Store page: https://www.sandbase.ai/model/particle/advertising-show
