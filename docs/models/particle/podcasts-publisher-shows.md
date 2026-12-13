# Particle Podcasts Publisher Shows API: pricing, parameters and code examples

`particle/podcasts-publisher-shows` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use to walk a network's catalogue by audience.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-publisher-shows", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-publisher-shows', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-publisher-shows", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-publisher-shows", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-publisher-shows` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

The Particle Podcasts Publisher Shows API returns a publisher's podcast catalogue sorted by audience popularity in descending order. It requires a publisher identifier or slug, such as 'iheartpodcasts' or 'bbc-radio-4'. Callers can optionally provide pagination limits and cursors to walk through the complete catalogue.

### Use cases

- List all podcast shows owned by a specific publisher ordered by audience size.
- Benchmark audience reach across a network's catalogue to identify their flagship titles.
- Paginate through a podcast network's entire portfolio to catalog active productions.
- Compare a publisher's popularity ranking against their ad volume using [particle/advertising-publisher-shows](/apis/particle/advertising-publisher-shows).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-publisher-shows" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "09c0e8d2ddb6ed3e08f3aaecdf4b1d23fe8d81892264d44f574bcb48ea398716",
      "capability": "podcasts/publisher/shows",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aj8NeSbb4jn",
      "feedbackToken": "v1.WyIwOWMwZThkMmRkYjZlZDNlMDhmM2FhZWNkZjRiMWQyM2ZlOGQ4MTg5MjI2NGQ0NGY1NzRiY2I0OGVhMzk4NzE2IiwicGFydGljbGUiLCJwb2RjYXN0cy9wdWJsaXNoZXIvc2hvd3MiLDE3OTcxODA5MD...",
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
      "providerRequestId": "bea1974b-faa1-41ca-9ab2-8a872d6e7a35"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of response objects containing operation status, metadata, or retrieved show data. |
| `alexandria[].alexandriaId` | Unique hex-encoded tracking identifier for the processed request item. |
| `alexandria[].capability` | The specific API capability executed, matching 'podcasts/publisher/shows'. |
| `alexandria[].provider` | The underlying data provider servicing the request, such as 'particle'. |
| `alexandria[].providerRequestId` | UUID assigned by the provider to identify this request execution. |
| `alexandria[].feedbackRef` | Alphanumeric reference string used for logging feedback on this request. |
| `alexandria[].feedbackToken` | Signed token string allowing authenticated submission of feedback for this operation. |
| `alexandria[].error.code` | Machine-readable error classification string, such as 'not_found'. |
| `alexandria[].error.status` | HTTP status code integer representing the error, such as 404. |

### Notes

- Publisher IDs and slugs should be retrieved from podcast or publisher search endpoints like [particle/podcasts-publishers](/apis/particle/podcasts-publishers) before making this call.
- Use the 'cursor' property from previous responses to walk subsequent pages without changing filter parameters.
- The 'limit' parameter accepts a number defining the maximum count of show records to return per page.
- If you require shows ranked by advertising volume instead of audience reach, use [particle/advertising-publisher-shows](/apis/particle/advertising-publisher-shows).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-publisher-shows.json`](../../../catalog/models/particle/podcasts-publisher-shows.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-publisher-shows
