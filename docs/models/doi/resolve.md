# DOI Resolve API: pricing, parameters and code examples

`doi/resolve` · data API · DOI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

You hold a DOI (or a doi.org link) and want its canonical landing URL, its registration agency and the raw handle record.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "doi/resolve"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('doi/resolve', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("doi/resolve", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "doi/resolve", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/doi/resolve` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `doi` | string |  | A DOI name such as `10.1038/nature12373`; `doi:` and `https://doi.org/...` forms are accepted.  |
| `url` | string |  | A pasted `https://doi.org/10.xxxx/...` (or dx.doi.org) link; exactly one of `doi` or `url`.  |

## Details

This API resolves a Digital Object Identifier (DOI) or doi.org URL to its target landing URL, handle records, and registration agency. It requires exactly one input: either a `doi` string or a full `url` link. Resolution data is retrieved directly from the Handle proxy without querying the publisher's site.

### Use cases

- Discover the canonical destination landing URL for a DOI without following HTTP redirects.
- Identify which registration agency manages a given DOI handle.
- Retrieve raw Handle System metadata values associated with an identifier.
- Normalize and inspect arbitrary `doi.org` or `dx.doi.org` links programmatically.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/doi/resolve" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `doi` | string | No | A DOI name such as `10.1038/nature12373`; `doi:` and `https://doi.org/...` forms are accepted. |
| `url` | string | No | A pasted `https://doi.org/10.xxxx/...` (or dx.doi.org) link; exactly one of `doi` or `url`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "6a546656d2c215558550f184763bfd3cf120ec274218c8543aef3e2429cb0f01",
      "capability": "identifiers/resolve",
      "error": {
        "code": "invalid_option",
        "message": "doi-org/resolve: data must NOT have fewer than 1 properties.",
        "status": 400
      },
      "feedbackRef": "aY7ONX5LxPh",
      "feedbackToken": "v1.WyI2YTU0NjY1NmQyYzIxNTU1ODU1MGYxODQ3NjNiZmQzY2YxMjBlYzI3NDIxOGM4NTQzYWVmM2UyNDI5Y2IwZjAxIiwiZG9pLW9yZyIsImlkZW50aWZpZXJzL3Jlc29sdmUiLDE3OTcxNTA1Mzld.SdcKx...",
      "provider": "doi-org"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of provider-level execution details and resolution results. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier for the request execution. |
| `alexandria[].capability` | Operation name associated with this request, such as `identifiers/resolve`. |
| `alexandria[].error.code` | Machine-readable error code string indicating the failure category. |
| `alexandria[].error.message` | Human-readable description of the error or validation failure. |
| `alexandria[].error.status` | HTTP status code integer associated with the error. |
| `alexandria[].feedbackRef` | Short tracking reference string used to report issues with this execution. |
| `alexandria[].provider` | Identifier string for the source provider, such as `doi-org`. |

### Notes

- Requests must contain exactly one property: either `doi` or `url`. Submitting an empty object results in an HTTP 400 error.
- The `doi` field accepts plain DOIs (`10.1038/...`), `doi:` URIs, or full `https://doi.org/...` URLs.
- To retrieve publication records instead of handle routing data, use [doi/metadata](/apis/doi/metadata), or inspect agency details via [doi/registration-agency](/apis/doi/registration-agency).
- Data comes from DOI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/doi/resolve.json`](../../../catalog/models/doi/resolve.json) · Store page: https://www.sandbase.ai/model/doi/resolve
