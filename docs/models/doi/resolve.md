# DOI Resolve API: pricing, parameters and code examples

`doi/resolve` · data API · DOI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You hold a DOI (or a doi.org link) and want its canonical landing URL, its registration agency and the raw handle record.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Resolve a DOI through the doi.org Handle proxy (`GET /api/handles/{doi}`): the URL it redirects to, every handle value and the registration agency (`GET /doiRA/{doi}`). Nothing is fetched from the publisher.

### When to use

You hold a DOI (or a doi.org link) and want its canonical landing URL, its registration agency and the raw handle record.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "doi": "10.5334/dsj-2017-040",
  "doi_url": "https://doi.org/10.5334/dsj-2017-040",
  "handle": "10.5334/dsj-2017-040",
  "observed_at_ms": 1790282594130,
  "registration_agency": "Crossref",
  "source_url": "https://doi.org/api/handles/10.5334/dsj-2017-040",
  "url": "http://datascience.codata.org/articles/10.5334/dsj-2017-040/",
  "value_count": 3,
  "values": [
    {
      "format": "string",
      "index": 1,
      "timestamp": "2017-08-18T13:49:50Z",
      "ttl": 86400,
      "type": "URL",
      "value": "http://datascience.codata.org/articles/10.5334/dsj-2017-040/"
    }
  ]
}
```

### Notes

- Data comes from DOI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/doi/resolve.json`](../../../catalog/models/doi/resolve.json) · Store page: https://www.sandbase.ai/model/doi/resolve
