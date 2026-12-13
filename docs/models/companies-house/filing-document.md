# Companies House Filing Document API: pricing, parameters and code examples

`companies-house/filing-document` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Return a stable public PDF filing link; optionally retrieve PDF bytes through validated redirects, capped at 5 MiB.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/filing-document", "company_number": "00445790", "transaction_id": "MzU1NzY4MTAxM2FkaXF6a2N4"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('companies-house/filing-document', {'company_number': '00445790', 'transaction_id': 'MzU1NzY4MTAxM2FkaXF6a2N4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("companies-house/filing-document", {
  "company_number": "00445790",
  "transaction_id": "MzU1NzY4MTAxM2FkaXF6a2N4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "companies-house/filing-document", sandbase.Params{
	"company_number": "00445790",
	"transaction_id": "MzU1NzY4MTAxM2FkaXF6a2N4",
})
```

Same call via the path form: `POST /v1/api/companies-house/filing-document` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `download` | boolean |  | False returns the stable link without fetching; true retrieves PDF bytes as base64, up to 5 MiB.  |
| `company_number` | string | yes | Eight-character company number, retaining prefixes and leading zeros. Pattern: ^[A-Z0-9]{8}$.  |
| `transaction_id` | string | yes | Pattern: ^[A-Za-z0-9_-]{1,200}$.  |

## Details

Return a stable public PDF filing link; optionally retrieve PDF bytes through validated redirects, capped at 5 MiB. Signed URLs are not returned.

### When to use

Return a stable public PDF filing link; optionally retrieve PDF bytes through validated redirects, capped at 5 MiB. Signed URLs are not returned.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/companies-house/filing-document" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_number": "00445790", "transaction_id": "MzU1NzY4MTAxM2FkaXF6a2N4"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_number` | string | Yes | Eight-character company number, retaining prefixes and leading zeros. Pattern: ^[A-Z0-9]{8}$. |
| `download` | boolean | No | False returns the stable link without fetching; true retrieves PDF bytes as base64, up to 5 MiB. |
| `transaction_id` | string | Yes | Pattern: ^[A-Za-z0-9_-]{1,200}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "bytes": null,
  "company_number": "00445790",
  "content_base64": null,
  "downloaded": false,
  "format": "pdf",
  "observed_at_ms": 1797128928845,
  "source_url": "https://find-and-update.company-information.service.gov.uk/company/00445790/filing-history/MzU1NzY4MTAxM2FkaXF6a2N4/document?format=pdf&download=0",
  "state": "link_only",
  "transaction_id": "MzU1NzY4MTAxM2FkaXF6a2N4"
}
```

### Notes

- Data comes from Companies House through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/filing-document.json`](../../../catalog/models/companies-house/filing-document.json) · Store page: https://www.sandbase.ai/model/companies-house/filing-document
