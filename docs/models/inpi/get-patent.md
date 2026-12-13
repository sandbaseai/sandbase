# INPI Get Patent API: pricing, parameters and code examples

`inpi/get-patent` · data API · INPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

When the publication number with its country prefix is known.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "inpi/get-patent", "id": "FR20242952-032"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('inpi/get-patent', {'id': 'FR20242952-032'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("inpi/get-patent", {
  "id": "FR20242952-032"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "inpi/get-patent", sandbase.Params{
	"id": "FR20242952-032",
})
```

Same call via the path form: `POST /v1/api/inpi/get-patent` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Publication country code + number, e.g. EP1035843.  |

## Details

This API retrieves a single patent record containing bibliographic details, applicant and inventor names, IPC classifications, priority claims, and abstract text. Requests require a publication identifier consisting of a country prefix and registration number, such as EP1035843 or FR3145888.

### Use cases

- Retrieving the registered inventors and applicant entities for a known patent publication number.
- Extracting IPC classification codes and abstract text to catalog technical inventions.
- Checking priority filing dates and application references for patent validity reviews.
- Fetching full bibliographic details for publication identifiers discovered via [inpi/search-patents](/apis/inpi/search-patents).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/inpi/get-patent" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "FR20242952-032"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Publication country code + number, e.g. EP1035843. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "b22e14ad1be658a821dec30edec201cc0c1600a131c8261e5cd02af61f1e38cb",
      "capability": "intellectual-property-registers/get_patent",
      "error": {
        "code": "not_found",
        "message": "no patent record for FR20242952032",
        "status": 404
      },
      "feedbackRef": "ayAqyaXzZQV",
      "feedbackToken": "v1.WyJiMjJlMTRhZDFiZTY1OGE4MjFkZWMzMGVkZWMyMDFjYzBjMTYwMGExMzFjODI2MWU1Y2QwMmFmNjFmMWUzOGNiIiwiZGF0YS1pbnBpLWZyIiwiaW50ZWxsZWN0dWFsLXByb3BlcnR5LXJlZ2lzdGVycy...",
      "nextStep": {
        "ifNotFound": {
          "call": {
            "capability": "report-missing-data",
            "options": {
              "need": "<exactly what data you needed>",
              "tried": [
                {
                  "input": "<exactly what you asked it>",
                  "outcome": "<what came back, or how it failed>",
                  "used": "<what you used>"
                }
              ]
            },
            "provider": "firecrawl"
          },
          "note": "If you have already tried everything you could to find this data and still could not find it, you can report it with firecrawl/report-missing-data. It is free."
        }
      },
      "provider": "data-inpi-fr",
      "providerRequestId": "4e274efc-aee1-4ad4-878b-d27079fffb45",
      "workflowRunId": "4e274efc-aee1-4ad4-878b-d27079fffb45"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique execution identifier assigned to the retrieval operation. |
| `alexandria[].capability` | The identifier of the capability executed, indicating the patent register operation. |
| `alexandria[].error.code` | Machine-readable error category string, such as not_found when a record does not exist. |
| `alexandria[].error.message` | Text explanation of the error, specifying the identifier that failed to match. |
| `alexandria[].error.status` | Numeric HTTP-equivalent status code corresponding to the error outcome. |
| `alexandria[].provider` | Name of the upstream registry service fulfilling the query. |
| `alexandria[].providerRequestId` | Unique identifier tracking the request at the registry level. |

### Notes

- Identifiers must start with a two-letter country or authority prefix followed by the publication number, such as FR3145888, EP1035843, or WO9918941.
- If a publication number is unknown, find it using [inpi/search-patents](/apis/inpi/search-patents) before calling this endpoint.
- Data comes from INPI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/inpi/get-patent.json`](../../../catalog/models/inpi/get-patent.json) · Store page: https://www.sandbase.ai/model/inpi/get-patent
