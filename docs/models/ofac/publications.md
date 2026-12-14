# OFAC Sanctions Publications API: pricing, parameters and code examples

`ofac/publications` · data API · OFAC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Track when OFAC published list changes, or find the publication id of a change to fetch its delta.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ofac/publications", "year": 1994}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ofac/publications', {'year': 1994})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ofac/publications", {
  "year": 1994
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ofac/publications", sandbase.Params{
	"year": 1994,
})
```

Same call via the path form: `POST /v1/api/ofac/publications` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `year` | number | yes | Year.  |

## Details

Sanctions List Service publication history for one year (GET /changes/history/{year}): every list publication's id and timestamp, newest first as the service orders them, plus the URL of the service's delta file for that publication (/changes/{publicationID}, a 302 to a presigned S3 object that expires after one hour, so it is a URL to follow at call time, not to store). `date_published` is the service's naive timestamp (US Eastern, no zone). A year with no publications is a successful empty result.

### When to use

Track when OFAC published list changes, or find the publication id of a change to fetch its delta.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ofac/publications" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"year": 1994}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `year` | number | Yes | Year. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "observed_at_ms": 1791163813722,
  "publications": [
    {
      "date_published": "2026-10-02T11:55:41.959593",
      "delta_url": "https://sanctionslistservice.ofac.treas.gov/changes/1045",
      "publication_id": 1045
    }
  ],
  "source_url": "https://sanctionslistservice.ofac.treas.gov/changes/history/2026",
  "year": 2026
}
```

### Notes

- Data comes from OFAC Sanctions and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ofac/publications.json`](../../../catalog/models/ofac/publications.json) · Store page: https://www.sandbase.ai/model/ofac/publications
