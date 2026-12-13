# Particle Podcasts Show Mentions API: pricing, parameters and code examples

`particle/podcasts-show-mentions` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use for how much one show talks about a person or company: an episode-level roll-up inside one podcast.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-show-mentions", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-show-mentions', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-show-mentions", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-show-mentions", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-show-mentions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `role` | string |  | Constrain how the entity participates.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `entity_id` | string |  | Entity slug (sam-altman, openai) or id.  |
| `company_id` | string |  | Company slug, domain or id; resolves to its linked entity.  |
| `published_after` | string |  | Only episodes published after this ISO 8601 date or date-time.  |
| `published_before` | string |  | Only episodes published before this ISO 8601 date or date-time.  |

## Details

Returns an episode-level list of appearances for a specific person or company across a single podcast show, ordered newest first. Each record includes entity salience, occurrence counts, and participation roles. Requests require a podcast show identifier along with either an entity or company identifier.

### Use cases

- Measure how frequently and prominently a company is discussed on a specific podcast over time.
- Verify whether a specific individual has appeared as a guest on a target show before pitching them.
- Filter a show's catalog to episodes that reference an entity within a defined date window.
- Analyze the shift in an entity's role from subject of discussion to direct podcast participant.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-show-mentions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `entity_id` | string | No | Entity slug (sam-altman, openai) or id. |
| `company_id` | string | No | Company slug, domain or id; resolves to its linked entity. |
| `role` | string | No | Constrain how the entity participates. |
| `published_after` | string | No | Only episodes published after this ISO 8601 date or date-time. |
| `published_before` | string | No | Only episodes published before this ISO 8601 date or date-time. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "6464acc24d3816128f7952e54497e270f981557b51164fbc94b85f1d39da01f1",
      "capability": "podcasts/show/mentions",
      "error": {
        "code": "missing_option",
        "message": "podcasts/show/mentions requires one of entity_id or company_id.",
        "status": 400
      },
      "feedbackRef": "aqRJJJrM3m0",
      "feedbackToken": "v1.WyI2NDY0YWNjMjRkMzgxNjEyOGY3OTUyZTU0NDk3ZTI3MGY5ODE1NTdiNTExNjRmYmM5NGI4NWYxZDM5ZGEwMWYxIiwicGFydGljbGUiLCJwb2RjYXN0cy9zaG93L21lbnRpb25zIiwxNzk3MTgwOTA1XQ...",
      "provider": "particle"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | Array containing provider execution results, response metadata, or error details. |
| `alexandria[].alexandriaId` | Unique hex-encoded tracking identifier for the request execution. |
| `alexandria[].capability` | The specific API capability invoked, set to 'podcasts/show/mentions'. |
| `alexandria[].provider` | The name of the service provider fulfilling the request, such as 'particle'. |
| `alexandria[].feedbackRef` | Alphanumeric reference string used for logging and provider feedback. |
| `alexandria[].feedbackToken` | Encoded security and tracing token associated with the API call. |
| `alexandria[].error.code` | Machine-readable error category string, such as 'missing_option'. |
| `alexandria[].error.message` | Human-readable explanation of why the request failed. |
| `alexandria[].error.status` | HTTP-equivalent numeric status code indicating the nature of the error. |

### Notes

- Requests require `id` (podcast slug, Particle ID, or Apple collection ID) and at least one of `entity_id` or `company_id`; omitting both returns a 400 `missing_option` error.
- Podcast slugs must come from prior API responses rather than manual construction to prevent 404 errors.
- Date filtering supports ISO 8601 strings via `published_after` and `published_before`, with result pagination handled by `limit` and an opaque `cursor`.
- To retrieve cross-show dialogue lines and spoken quotes rather than single-show aggregated episode counts, use [particle/podcasts-mentions](/apis/particle/podcasts-mentions).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-show-mentions.json`](../../../catalog/models/particle/podcasts-show-mentions.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-show-mentions
