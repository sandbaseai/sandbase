# Particle People Guest Shows API: pricing, parameters and code examples

`particle/people-guest-shows` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use for the set of shows behind a guest rather than the episodes: which shows book them and how often.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/people-guest-shows", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/people-guest-shows', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/people-guest-shows", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/people-guest-shows", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/people-guest-shows` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

This API retrieves a distinct list of podcast shows on which a specified guest has appeared, along with appearance counts, first and last appearance dates, and show-level bias and suitability scores. It requires a guest identifier—such as a person slug, entity slug, or encoded ID—and supports optional limit and cursor parameters for pagination.

### Use cases

- Analyze which podcast shows frequently book a specific guest.
- Evaluate the content suitability and editorial bias of the shows where a guest regularly appears.
- Track the timeline of a guest's podcast tour by checking their first and last appearance dates per show.
- Build outreach and PR lists by identifying podcast shows receptive to specific speaker profiles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/people-guest-shows" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "fe8fe28efea75a531cf9961dd8d86264241454832c33d6c6f7ffd31a6723f680",
      "capability": "people/guest/shows",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aTX2CzbJ0gp",
      "feedbackToken": "v1.WyJmZThmZTI4ZWZlYTc1YTUzMWNmOTk2MWRkOGQ4NjI2NDI0MTQ1NDgzMmMzM2Q2YzZmN2ZmZDMxYTY3MjNmNjgwIiwicGFydGljbGUiLCJwZW9wbGUvZ3Vlc3Qvc2hvd3MiLDE3OTcxODA5MjJd.ulW-v...",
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
      "providerRequestId": "681ecceb-af59-4278-afb2-8d07f7ebcce0"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | The list of execution results and metadata returned by the provider. |
| `alexandria[].alexandriaId` | A unique 64-character hexadecimal identifier assigned to this request execution. |
| `alexandria[].capability` | The provider capability invoked, represented as a string path such as 'people/guest/shows'. |
| `alexandria[].error.code` | A machine-readable error string indicating why the request failed, such as 'not_found'. |
| `alexandria[].error.message` | A human-readable explanation of the error providing guidance on valid identifiers. |
| `alexandria[].error.status` | The HTTP status code corresponding to the error, such as 404. |
| `alexandria[].feedbackRef` | A short alphanumeric tracking reference for user feedback on the query. |
| `alexandria[].feedbackToken` | An encoded token string used to report issues or missing data for this specific query. |
| `alexandria[].provider` | The name of the upstream service fulfilling the request. |

### Notes

- Pass a person slug (recommended), a knowledge-graph entity slug, or an encoded person ID; invalid identifiers return a 404 error message recommending that slugs be sourced from search endpoints.
- Pagination is controlled using the numeric `limit` parameter (defaults to 25) and an opaque `cursor` string obtained from previous responses.
- To inspect individual episode appearances instead of distinct shows, use [particle/people-guest-appearances](/apis/particle/people-guest-appearances).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/people-guest-shows.json`](../../../catalog/models/particle/people-guest-shows.json) · Store page: https://www.sandbase.ai/model/particle/people-guest-shows
