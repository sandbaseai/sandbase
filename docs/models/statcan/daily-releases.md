# Statistics Canada Daily Releases API: pricing, parameters and code examples

`statcan/daily-releases` · data API · Statistics Canada · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To see what Statistics Canada released most recently.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "statcan/daily-releases"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('statcan/daily-releases', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("statcan/daily-releases", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "statcan/daily-releases", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/statcan/daily-releases` with the body above minus `model`.

## Details

The Daily's 'In the news' page: the latest release day and each release published that day, with its theme, one-paragraph summary and article URL for daily_release.

### When to use

To see what Statistics Canada released most recently.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/statcan/daily-releases" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": "Source: Statistics Canada. Reproduced and distributed on an \"as is\" basis under the Statistics Canada Open Licence.",
  "count": 4,
  "observed_at_ms": 1792968969133,
  "release_day": "Friday, October 23, 2026",
  "releases": [
    {
      "summary": "Retail sales increased 1.2% to $74.6 billion in August. Sales were up in all nine subsectors, led by increases at motor vehicle and parts dealers.",
      "theme": "Retail and wholesale",
      "title": "Retail trade, August 2026",
      "url": "https://www150.statcan.gc.ca/n1/daily-quotidien/261023/dq261023a-eng.htm"
    }
  ],
  "source_url": "https://www150.statcan.gc.ca/n1/dai-quo/index-eng.htm"
}
```

### Notes

- Data comes from Statistics Canada and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/statcan/daily-releases.json`](../../../catalog/models/statcan/daily-releases.json) · Store page: https://www.sandbase.ai/model/statcan/daily-releases
