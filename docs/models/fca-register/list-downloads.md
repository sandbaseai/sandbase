# FCA Register List Downloads API: pricing, parameters and code examples

`fca-register/list-downloads` · data API · FCA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You want a whole register extract (investment firms, PSD/EMD agents, appointed representatives ...) rather than per-record calls.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fca-register/list-downloads"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fca-register/list-downloads', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fca-register/list-downloads", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fca-register/list-downloads", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fca-register/list-downloads` with the body above minus `model`.

## Details

List the bulk CSV extracts the register offers on /s/resources (ShPo_LEX_Reg_SearchController.getDownloadsList): name, title, absolute download URL and last-modified time. The extracts refresh daily.

### When to use

You want a whole register extract (investment firms, PSD/EMD agents, appointed representatives ...) rather than per-record calls.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fca-register/list-downloads" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 17,
  "downloads": [
    {
      "last_modified": "2017-10-20T13:50:39.000Z",
      "name": "Readme",
      "order": 0,
      "title": "Downloads Description (DOC)",
      "url": "https://register.fca.org.uk/servlet/servlet.FileDownload?file=015b0000006CXKz"
    }
  ],
  "observed_at_ms": 1797196983919
}
```

### Notes

- Data comes from FCA Register and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fca-register/list-downloads.json`](../../../catalog/models/fca-register/list-downloads.json) · Store page: https://www.sandbase.ai/model/fca-register/list-downloads
