# Particle People Show Guests API: pricing, parameters and code examples

`particle/people-show-guests` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use for who has been on a show and how often.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/people-show-guests", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/people-show-guests', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/people-show-guests", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/people-show-guests", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/people-show-guests` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

Returns the identified guests of a podcast show grouped by individual, including appearance counts and their first and last appearance dates. The endpoint requires a podcast slug, Particle ID, or numeric Apple collection ID as the `id` parameter. Slugs must be obtained directly from search or lookup endpoints rather than constructed manually.

### Use cases

- Identify frequent repeat guests across a podcast's broadcast history.
- Find the first and most recent appearance dates for specific podcast interviewees.
- Evaluate historical guest demographics and expertise areas before pitching new topics.
- Audit guest frequency to avoid rebooking recent interviewees too quickly.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/people-show-guests" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "8fdf0ca5085a4d4bfb9aa35aaa47239e5d5e4e1a0feccf79448b121f7071f1cd",
      "capability": "people/show-guests",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "a9INXBaZmtq",
      "feedbackToken": "v1.WyI4ZmRmMGNhNTA4NWE0ZDRiZmI5YWEzNWFhYTQ3MjM5ZTVkNWU0ZTFhMGZlY2NmNzk0NDhiMTIxZjcwNzFmMWNkIiwicGFydGljbGUiLCJwZW9wbGUvc2hvdy1ndWVzdHMiLDE3OTcxODA5MjRd.mENAw...",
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
      "providerRequestId": "e1f354e9-22ea-43f3-b6aa-945002b61f39"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of response objects containing query execution details, provider metadata, and payload results. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier assigned to the request execution. |
| `alexandria[].capability` | Identifier of the requested capability, such as 'people/show-guests'. |
| `alexandria[].error.code` | Machine-readable error string indicating the failure reason, such as 'not_found'. |
| `alexandria[].error.message` | Human-readable explanation of why the query failed and recommended remediation steps. |
| `alexandria[].error.status` | Standard HTTP status code representing the outcome of the capability call, such as 404. |
| `alexandria[].provider` | Backend service identifier that processed the guest data request. |

### Notes

- Use IDs or slugs obtained directly from [particle/podcasts-search](/apis/particle/podcasts-search); constructed slugs will return a 404 error.
- Paginate using the opaque `cursor` string received from a previous response while preserving all other request parameters.
- To discover prospective booking targets rather than past guests, query [particle/people-show-recommended-guests](/apis/particle/people-show-recommended-guests).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/people-show-guests.json`](../../../catalog/models/particle/people-show-guests.json) · Store page: https://www.sandbase.ai/model/particle/people-show-guests
