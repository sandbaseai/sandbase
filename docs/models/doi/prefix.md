# DOI Prefix API: pricing, parameters and code examples

`doi/prefix` · data API · DOI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Learn which agency and which metadata endpoint serve every DOI under a prefix.

## Pricing

- **$0.01 per call** (USD)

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

Who administers a DOI prefix: the registration agency (`GET /doiRA/{prefix}`), the prefix handle's `HS_SERV` service handle (`GET /api/handles/{prefix}`) and that service's display name and content-negotiation location template (`GET /api/handles/10.SERV/{ra}`).

### When to use

Learn which agency and which metadata endpoint serve every DOI under a prefix.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "content_negotiation_templates": [
    "https://api.crossref.org/v1/works/{hdl}/transform"
  ],
  "observed_at_ms": 1790282620749,
  "prefix": "10.1038",
  "registration_agency": "Crossref",
  "service_handle": "10.SERV/CROSSREF",
  "service_name": "Crossref",
  "service_updated_at": "2016-09-21T20:45:23Z",
  "source_url": "https://doi.org/doiRA/10.1038",
  "state": "registered"
}
```

### Notes

- Data comes from DOI through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/doi/prefix.json`](../../../catalog/models/doi/prefix.json) · Store page: https://www.sandbase.ai/model/doi/prefix
