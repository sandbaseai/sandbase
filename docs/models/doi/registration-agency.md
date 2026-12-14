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
  -d '{"model": "doi/registration-agency", "dois": ["[]"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('doi/registration-agency', {'dois': ['[]']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("doi/registration-agency", {
  "dois": [
    "[]"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "doi/registration-agency", sandbase.Params{
	"dois": []any{"[]"},
})
```

Same call via the path form: `POST /v1/api/doi/registration-agency` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `dois` | array | yes | 1 to 50 DOIs.  |

## Details

Which registration agency (Crossref, DataCite, mEDRA, JaLC, EIDR, KISTI, ...) registered each DOI, for up to 50 DOIs in one `GET /doiRA/{a},{b},...` request. Unregistered DOIs are reported per row; the call fails with `not_found` only when none of them is registered.

### When to use

Triage a list of DOIs before fetching metadata: which are real, and which agency's metadata service will answer.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/doi/registration-agency" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"dois": ["[]"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `dois` | array<string> | Yes | 1 to 50 DOIs. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "observed_at_ms": 1790282603266,
  "registered_count": 2,
  "requested_count": 3,
  "results": [
    {
      "doi": "10.1038/nature12373",
      "registration_agency": "Crossref",
      "state": "registered",
      "upstream_status": null
    }
  ],
  "source_url": "https://doi.org/doiRA/10.1038/nature12373,10.5438/0012,10.9999/does-not-exist-xyz"
}
```

### Notes

- Data comes from DOI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/doi/registration-agency.json`](../../../catalog/models/doi/registration-agency.json) · Store page: https://www.sandbase.ai/model/doi/registration-agency
