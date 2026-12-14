# DOI Prefix API: pricing, parameters and code examples

`doi/prefix` · data API · DOI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Learn which agency and which metadata endpoint serve every DOI under a prefix.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "doi/prefix", "prefix": "10.1038"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('doi/prefix', {'prefix': '10.1038'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("doi/prefix", {
  "prefix": "10.1038"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "doi/prefix", sandbase.Params{
	"prefix": "10.1038",
})
```

Same call via the path form: `POST /v1/api/doi/prefix` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `prefix` | string | yes | A DOI prefix such as `10.1038`; `0.NA/10.1038`, a full DOI or a doi.org link are reduced to the prefix.  |

## Details

The DOI Prefix API returns administrative details for a specific DOI prefix, including the responsible registration agency and associated service handles. It accepts a prefix string or full DOI and provides the templates required to query metadata for items under that prefix.

### Use cases

- Identify the registration agency administering a specific publisher's DOI prefix.
- Retrieve the content negotiation URL template used to fetch metadata for DOIs under a prefix.
- Verify whether a given DOI prefix is actively registered in the DOI handle system.
- Route automated metadata collection jobs to the correct agency endpoint based on the prefix.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/doi/prefix" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"prefix": "10.1038"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `prefix` | string | Yes | A DOI prefix such as `10.1038`; `0.NA/10.1038`, a full DOI or a doi.org link are reduced to the prefix. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "content_negotiation_templates": [
    "https://api.crossref.org/v1/works/{hdl}/transform"
  ],
  "observed_at_ms": 1797150538162,
  "prefix": "10.1038",
  "registration_agency": "Crossref",
  "service_handle": "10.SERV/CROSSREF",
  "service_name": "Crossref",
  "service_updated_at": "2016-09-21T20:45:23Z",
  "source_url": "https://doi.org/doiRA/10.1038",
  "state": "registered"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `content_negotiation_templates[]` | URL templates that describe how to request content negotiation endpoints for handles under this prefix, containing the placeholder `{hdl}`. |
| `observed_at_ms` | Unix timestamp in milliseconds representing when the prefix administration data was retrieved. |
| `prefix` | The normalized DOI prefix string, such as `10.1038`. |
| `registration_agency` | The standard name of the registration agency that administers the prefix, such as Crossref. |
| `service_handle` | The DOI handle identifier for the administrative service handling the prefix, formatted like `10.SERV/CROSSREF`. |
| `service_name` | The display name of the administrative service tied to the prefix handle. |
| `service_updated_at` | ISO 8601 UTC timestamp recording when the service handle record was last updated. |
| `source_url` | The upstream DOI registration agency lookup URL queried for this prefix. |
| `state` | The registration status of the prefix, such as `registered`. |

### Notes

- Inputs can be passed as a bare prefix (e.g., `10.1038`), an internal handle format (`0.NA/10.1038`), a complete DOI, or a full doi.org URL; all are normalized to the prefix.
- If you only need to determine the governing agency without handle service templates, use [doi/registration-agency](/apis/doi/registration-agency).
- To resolve metadata for a complete DOI rather than inspecting prefix routing, use [doi/metadata](/apis/doi/metadata).
- Data comes from DOI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/doi/prefix.json`](../../../catalog/models/doi/prefix.json) · Store page: https://www.sandbase.ai/model/doi/prefix
