# INPI Get Patent API: pricing, parameters and code examples

`inpi/get-patent` · data API · INPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

When the publication number with its country prefix is known.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

One patent record by publication identifier (EP1035843, FR3145888, WO9918941): title, publication and application references, applicants, inventors, IPC classes, priority claims and abstract.

### When to use

When the publication number with its country prefix is known.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "abstract": "The present invention relates to the use of an I h chanel modular in the manufacture of a medicament for use in psychiatry. To certain novel methanamine deri...",
  "applicants": [
    {
      "city": null,
      "country": "NL",
      "identifier": null,
      "name": "AKZO NOBEL NV"
    }
  ],
  "application": {
    "country": "EP",
    "date": "1998-10-14",
    "kind": "A",
    "number": "98966232"
  },
  "filing_language": "fr",
  "id": "EP1035843",
  "inventors": [
    {
      "city": null,
      "country": "NL",
      "identifier": null,
      "name": "DIJCKS FREDERICUS ANTONIUS"
    }
  ],
  "ipc_classes": [
    "G01N 33/50"
  ],
  "last_update": {
    "ccp": "2026-09-18T03:18:22Z",
    "eu": "2026-09-18T09:17:07Z",
    "fr": "2026-09-18T03:00:42Z",
    "wo": "2026-09-18T03:18:21Z"
  },
  "observed_at_ms": 1790188971721,
  "origin": "EP",
  "priority_claims": [
    {
      "country": "US",
      "date": "1997-10-14",
      "kind": "A",
      "number": "95035997"
    }
  ],
  "publication": {
    "country": "EP",
    "date": "2000-09-20",
    "kind": "A2",
    "number": "1035843"
  },
  "source": "data.inpi.fr",
  "title": "MODULATEURS DE CANAL I h?",
  "url": "https://data.inpi.fr/brevets/EP1035843"
}
```

### Notes

- Data comes from INPI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/inpi/get-patent.json`](../../../catalog/models/inpi/get-patent.json) · Store page: https://www.sandbase.ai/model/inpi/get-patent
