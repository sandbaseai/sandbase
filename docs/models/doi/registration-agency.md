# DOI Registration Agency API: pricing, parameters and code examples

`doi/registration-agency` · data API · DOI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Triage a list of DOIs before fetching metadata: which are real, and which agency's metadata service will answer.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "doi/registration-agency", "dois": ["10.1038/nature12373"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('doi/registration-agency', {'dois': ['10.1038/nature12373']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("doi/registration-agency", {
  "dois": [
    "10.1038/nature12373"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "doi/registration-agency", sandbase.Params{
	"dois": []any{"10.1038/nature12373"},
})
```

Same call via the path form: `POST /v1/api/doi/registration-agency` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `dois` | array | yes | 1 to 50 DOIs.  |

## Details

The DOI Registration Agency API determines the registration agency and status for a given batch of Digital Object Identifiers. It accepts an array of 1 to 50 DOIs per request and reports whether each identifier is registered, alongside the responsible authority such as Crossref or DataCite.

### Use cases

- Identify which downstream metadata service to query for a given DOI before making content requests.
- Verify whether a collection of user-submitted DOIs are valid and active in the global registry.
- Route incoming research identifiers to agency-specific ingestion pipelines such as Crossref, DataCite, or JaLC.
- Filter out unregistered or invalid DOIs from large bibliographic datasets prior to indexing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/doi/registration-agency" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"dois": ["10.1038/nature12373"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `dois` | array<string> | Yes | 1 to 50 DOIs. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "observed_at_ms": 1797239614526,
  "registered_count": 1,
  "requested_count": 1,
  "results": [
    {
      "doi": "10.1038/nature12373",
      "registration_agency": "Crossref",
      "state": "registered",
      "upstream_status": null
    }
  ],
  "source_url": "https://doi.org/doiRA/10.1038/nature12373"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `observed_at_ms` | The Unix timestamp in milliseconds indicating when the registry status was checked. |
| `registered_count` | The total number of submitted DOIs that are actively registered in the system. |
| `requested_count` | The total number of DOIs provided in the request batch. |
| `results[]` | A list containing the resolution status and agency details for each evaluated DOI. |
| `results[].doi` | The specific Digital Object Identifier evaluated in the result item. |
| `results[].registration_agency` | The name of the agency managing the DOI registration, such as Crossref, or null if unregistered. |
| `results[].state` | The current registration state of the identifier, such as 'registered'. |
| `results[].upstream_status` | Any status code or message returned by the underlying registry lookup, or null if clean. |
| `source_url` | The upstream registry endpoint URL queried to generate the batch response. |

### Notes

- Accepts a minimum of 1 and a maximum of 50 DOIs per request.
- Individual unregistered DOIs are reported in the results array; the request returns a not_found error only when none of the submitted DOIs are registered.
- After discovering the managing agency, fetch full publication records using the [doi/metadata](/apis/doi/metadata) API or navigate to the target resource with [doi/resolve](/apis/doi/resolve).
- Data comes from DOI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/doi/registration-agency.json`](../../../catalog/models/doi/registration-agency.json) · Store page: https://www.sandbase.ai/model/doi/registration-agency
