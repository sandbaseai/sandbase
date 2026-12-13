# Particle People External Links API: pricing, parameters and code examples

`particle/people-external-links` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use to get a person's LinkedIn or social handles.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/people-external-links", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/people-external-links', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/people-external-links", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/people-external-links", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/people-external-links` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id.  |
| `limit` | number |  | Maximum records to return. Omit for all of them.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

This API returns known third-party profiles for a specified person, including URLs and identifiers for platforms like LinkedIn, Wikipedia, and social media. It requires a person slug, knowledge-graph entity slug, or encoded person ID. Optional parameters allow paging through results using a cursor and setting record limits.

### Use cases

- Retrieve LinkedIn profile URLs for podcast guests to aid outreach and background research.
- Collect verified social media handles to display on speaker and guest biography pages.
- Find Wikipedia links associated with a public figure to cross-reference identity data.
- Extract third-party account identifiers to enrich person records within an internal CRM.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/people-external-links" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id. |
| `limit` | number | No | Maximum records to return. Omit for all of them. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "d1bfaa286e7b57c2f3f139dfe853e77a38fb1cea4b056f8f90a5120c615c1c74",
      "capability": "people/external-links",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aZ3Mp3s4-Ug",
      "feedbackToken": "v1.WyJkMWJmYWEyODZlN2I1N2MyZjNmMTM5ZGZlODUzZTc3YTM4ZmIxY2VhNGIwNTZmOGY5MGE1MTIwYzYxNWMxYzc0IiwicGFydGljbGUiLCJwZW9wbGUvZXh0ZXJuYWwtbGlua3MiLDE3OTcxODA5MjBd.t...",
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
      "providerRequestId": "09c74370-a737-41b3-9841-f7b2eff94018"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of provider execution envelopes returned for the request. |
| `alexandria[].alexandriaId` | Unique hex-encoded execution identifier for the query. |
| `alexandria[].capability` | Name of the requested capability, specifically people/external-links. |
| `alexandria[].error.code` | Error code string returned if the request fails, such as not_found. |
| `alexandria[].error.message` | Human-readable description explaining why the lookup failed. |
| `alexandria[].error.status` | HTTP status code associated with the error response, such as 404. |
| `alexandria[].provider` | Upstream data service handling the capability call. |
| `alexandria[].providerRequestId` | UUID tracking identifier generated by the upstream provider. |

### Notes

- The id parameter requires a person slug, knowledge-graph entity slug, or encoded person ID; invalid identifiers return a 404 not_found error.
- Omitting the limit parameter returns all known external links at once, while cursor handles pagination across multiple pages.
- To look up person entities starting from a social media handle or profile URL instead, use [particle/entities-lookup](/apis/particle/entities-lookup).
- For basic person metadata and bio details rather than link lists, see [particle/people-profile](/apis/particle/people-profile).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/people-external-links.json`](../../../catalog/models/particle/people-external-links.json) · Store page: https://www.sandbase.ai/model/particle/people-external-links
