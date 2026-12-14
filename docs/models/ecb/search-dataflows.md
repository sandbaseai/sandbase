# ECB Search Dataflows API: pricing, parameters and code examples

`ecb/search-dataflows` · data API · European Central Bank · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Finding which ECB dataflow holds a statistic, or which dimension codes make up a series key, before calling series.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ecb/search-dataflows"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ecb/search-dataflows', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ecb/search-dataflows", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ecb/search-dataflows", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/ecb/search-dataflows` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `key` | string |  | With flow: a partial key that narrows the description, e.g. D..EUR.SP00.A for daily euro reference rates.  |
| `flow` | string |  | Describe this dataflow instead of listing: its dimensions in key order with the codes that currently carry data, so a series key can be built.  |
| `query` | string |  | Case-insensitive words that must all appear in the dataflow id, name or description, e.g. "exchange", "interest rate", "HICP". Empty lists all ECB dataflows.  |
| `max_codes` | number |  | With flow: maximum codes listed per dimension.  |
| `code_query` | string |  | With flow: keep only codes whose id or name contains this text, e.g. "dollar".  |

## Details

List or keyword-search the ECB Data Portal's dataflows (about 100: EXR, EST, FM, ICP, BSI, MIR, YC, BOP, ...) by id, name and description; or, with `flow`, describe one dataflow's dimensions in key order with the codes that currently carry data (optionally narrowed by a partial key and a code text filter) so a series key can be built for `series`.

### When to use

Finding which ECB dataflow holds a statistic, or which dimension codes make up a series key, before calling series.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ecb/search-dataflows" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `code_query` | string | No | With flow: keep only codes whose id or name contains this text, e.g. "dollar". |
| `flow` | string | No | Describe this dataflow instead of listing: its dimensions in key order with the codes that currently carry data, so a series key can be built. |
| `key` | string | No | With flow: a partial key that narrows the description, e.g. D..EUR.SP00.A for daily euro reference rates. |
| `max_codes` | number | No | With flow: maximum codes listed per dimension. |
| `query` | string | No | Case-insensitive words that must all appear in the dataflow id, name or description, e.g. "exchange", "interest rate", "HICP". Empty lists all ECB dataflows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": "Source: European Central Bank (ECB Data Portal)",
  "dataflows": [
    {
      "agency": "ECB",
      "description": null,
      "id": "AGR",
      "name": "AGR",
      "portal_url": "https://data.ecb.europa.eu/data/datasets/AGR",
      "structure_id": "ECB_BCS1",
      "version": "1.0"
    }
  ],
  "match_count": 106,
  "mode": "list",
  "observed_at_ms": 1797196901479,
  "query": "",
  "source_url": "https://data-api.ecb.europa.eu/service/dataflow/ECB",
  "structure": null,
  "terms_url": "https://www.ecb.europa.eu/services/disclaimer/html/index.en.html",
  "total_dataflows": 106
}
```

### Notes

- Data comes from ECB and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ecb/search-dataflows.json`](../../../catalog/models/ecb/search-dataflows.json) · Store page: https://www.sandbase.ai/model/ecb/search-dataflows
