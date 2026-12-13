# Particle People Profile API: pricing, parameters and code examples

`particle/people-profile` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Use to go from a name on an episode to the person: who they are, where they work and worked, and their profile links.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/people-profile", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/people-profile', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/people-profile", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/people-profile", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/people-profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id.  |

## Details

The Particle People Profile API retrieves structured biographical and professional information for an individual, including their name, bio, company role history ordered from most recent, external links, and linked knowledge-graph entities. It requires an identifier parameter such as a person slug, entity slug, or encoded ID.

### Use cases

- Look up the professional background and work history of a podcast host or guest.
- Resolve a speaker's name or slug from an episode into their standard knowledge-graph entity.
- Retrieve verified external social and professional profile links for an individual.
- Identify current and past corporate affiliations for an individual appearing on audio programs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/people-profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "b8582d4a11c49e1f93d1015bbf2838fa5370f5a81213787de6de018c41b1c506",
      "capability": "people/profile",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "a6lTAKeDU2M",
      "feedbackToken": "v1.WyJiODU4MmQ0YTExYzQ5ZTFmOTNkMTAxNWJiZjI4MzhmYTUzNzBmNWE4MTIxMzc4N2RlNmRlMDE4YzQxYjFjNTA2IiwicGFydGljbGUiLCJwZW9wbGUvcHJvZmlsZSIsMTc5NzE4MDkxOV0.s1UcUfS98S...",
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
      "providerRequestId": "08e65141-40ab-4161-b3f1-461fe19f586a"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | A list of provider response objects containing execution results or error details for the requested identifier. |
| `alexandria[].alexandriaId` | A unique hex identifier generated for the specific request execution. |
| `alexandria[].capability` | The specific capability invoked, set to people/profile. |
| `alexandria[].provider` | The underlying data provider servicing the request, such as particle. |
| `alexandria[].providerRequestId` | A UUID assigned to the query execution by the data provider. |
| `alexandria[].error.code` | A machine-readable error string indicating the outcome, such as not_found. |
| `alexandria[].error.status` | The HTTP status code associated with the error condition, such as 404. |
| `alexandria[].error.message` | A human-readable explanation of why the record was not located. |
| `alexandria[].feedbackToken` | A signed security token used to submit feedback regarding this lookup response. |

### Notes

- The id field accepts a person slug (recommended), a knowledge-graph entity slug, or an encoded person identifier.
- If an ID is invalid or cannot be found, the API returns a 404 not_found error inside the response object recommending that IDs or slugs be obtained from a search query.
- To look up podcast appearances for a person rather than their profile metadata, use [particle/people-guest](/apis/particle/people-guest).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/people-profile.json`](../../../catalog/models/particle/people-profile.json) · Store page: https://www.sandbase.ai/model/particle/people-profile
