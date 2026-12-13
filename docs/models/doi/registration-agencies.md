# DOI Registration Agencies API: pricing, parameters and code examples

`doi/registration-agencies` · data API · DOI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

List the agencies that issue DOIs and where to find them.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "doi/registration-agencies"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('doi/registration-agencies', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("doi/registration-agencies", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "doi/registration-agencies", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/doi/registration-agencies` with the body above minus `model`.

## Details

The DOI Foundation's directory of registration agencies (www.doi.org/the-community/existing-registration-agencies/): name, website and description of each agency.

### When to use

List the agencies that issue DOIs and where to find them.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/doi/registration-agencies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "agencies": [
    {
      "description": "Airiti DOI is a Taiwan-based registration agency operated by Airiti, which is a service provider deeply involved in the scholarly community of the Chinese-sp...",
      "name": "Airiti DOI",
      "website": "http://www.airiti.com/en/page_doi.html"
    }
  ],
  "count": 12,
  "observed_at_ms": 1790282681112,
  "source_url": "https://www.doi.org/the-community/existing-registration-agencies/"
}
```

### Notes

- Data comes from DOI through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/doi/registration-agencies.json`](../../../catalog/models/doi/registration-agencies.json) · Store page: https://www.sandbase.ai/model/doi/registration-agencies
