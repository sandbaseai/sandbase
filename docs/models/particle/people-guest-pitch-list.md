# Particle People Guest Pitch List API: pricing, parameters and code examples

`particle/people-guest-pitch-list` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use to build a pitch list for a guest: the shows most like the ones that already booked them, with the venues to cite.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/people-guest-pitch-list", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/people-guest-pitch-list', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/people-guest-pitch-list", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/people-guest-pitch-list", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/people-guest-pitch-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `include` | string |  | Pass via to attach, per recommendation, the person's own shows that led to it.  |

## Details

This API generates a targeted podcast pitch list for a person by returning shows they have not yet appeared on, ranked by similarity to shows that previously booked them. It requires a person slug, entity slug, or encoded person identifier, with an optional parameter to include the specific prior appearances that justified each recommendation.

### Use cases

- Build outreach target lists for a guest based on thematic similarity to podcasts they have previously visited.
- Identify specific past appearances to reference as proof of fit when pitching a speaker to new podcast hosts.
- Expand a public relations campaign by discovering adjacent shows within the same domain as a client's past interviews.
- Filter prospective podcast venues to avoid pitching shows where a speaker has already appeared.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/people-guest-pitch-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id. |
| `include` | string | No | Pass via to attach, per recommendation, the person's own shows that led to it. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "cc81a86a7da2c0cc6fc6713c6908e30e2b35961e33bf5154feb472a9c6910164",
      "capability": "people/guest/pitch-list",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aHifXWz6mfi",
      "feedbackToken": "v1.WyJjYzgxYTg2YTdkYTJjMGNjNmZjNjcxM2M2OTA4ZTMwZTJiMzU5NjFlMzNiZjUxNTRmZWI0NzJhOWM2OTEwMTY0IiwicGFydGljbGUiLCJwZW9wbGUvZ3Vlc3QvcGl0Y2gtbGlzdCIsMTc5NzE4MDkyM1...",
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
      "providerRequestId": "d0cd2309-0d3c-49dc-99f3-8380fe1044a1"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | The list of result objects containing the capability response or diagnostic information. |
| `alexandria[].alexandriaId` | Unique internal identifier for the platform response record. |
| `alexandria[].capability` | The name of the evaluated capability, in this case 'people/guest/pitch-list'. |
| `alexandria[].error.code` | Machine-readable status string returned when the person record cannot be resolved, such as 'not_found'. |
| `alexandria[].error.message` | Human-readable explanation of why the pitch list query failed. |
| `alexandria[].error.status` | Standard HTTP error status integer associated with the response error, such as 404. |
| `alexandria[].providerRequestId` | Unique tracking identifier assigned to the request by the underlying provider. |

### Notes

- Query identifiers should be valid person slugs or IDs; you can verify a person's guest history first using [particle/people-guest-shows](/apis/particle/people-guest-shows) or [particle/people-profile](/apis/particle/people-profile).
- Setting the 'include' parameter to 'via' appends the person's previous show appearances that triggered each pitch recommendation.
- Pagination is handled using the opaque 'cursor' string returned from preceding calls alongside an optional 'limit' integer.
- If the target individual has no past guest appearances on record, the API returns an empty recommendation list.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/people-guest-pitch-list.json`](../../../catalog/models/particle/people-guest-pitch-list.json) · Store page: https://www.sandbase.ai/model/particle/people-guest-pitch-list
