# Ballotpedia Geocode Address API: pricing, parameters and code examples

`ballotpedia/geocode-address` · data API · Ballotpedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Start here when you have an address; every other function takes a coordinate or an id.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ballotpedia/geocode-address", "address_param": "100 N Carroll St, Madison, WI, 53703, USA"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ballotpedia/geocode-address', {'address_param': '100 N Carroll St, Madison, WI, 53703, USA'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ballotpedia/geocode-address", {
  "address_param": "100 N Carroll St, Madison, WI, 53703, USA"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ballotpedia/geocode-address", sandbase.Params{
	"address_param": "100 N Carroll St, Madison, WI, 53703, USA",
})
```

Same call via the path form: `POST /v1/api/ballotpedia/geocode-address` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `address_param` | string | yes | US street address, e.g. "100 N Carroll St, Madison, WI 53703".  |

## Details

Resolve a US street address to the latitude/longitude Ballotpedia's lookup tools use. Runs Ballotpedia's address autocomplete (Esri via Amazon Location, US only) and geocodes the best suggestion. Returns not_found when the address produces no suggestion.

### When to use

Start here when you have an address; every other function takes a coordinate or an id.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ballotpedia/geocode-address" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"address_param": "100 N Carroll St, Madison, WI, 53703, USA"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `address_param` | string | Yes | US street address, e.g. "100 N Carroll St, Madison, WI 53703". |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "address": "100 N Carroll St, Madison, WI, 53703, USA",
  "data_source": "Esri",
  "lat": 43.07545298388,
  "long": -89.388080960786,
  "observed_at_ms": 1790230417265,
  "query": "100 N Carroll St, Madison, WI 53703",
  "suggestions": [
    "100 N Carroll St, Madison, WI, 53703, USA"
  ]
}
```

### Notes

- Data comes from Ballotpedia through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ballotpedia/geocode-address.json`](../../../catalog/models/ballotpedia/geocode-address.json) · Store page: https://www.sandbase.ai/model/ballotpedia/geocode-address
