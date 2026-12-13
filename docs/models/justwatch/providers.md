# JustWatch Providers API: pricing, parameters and code examples

`justwatch/providers` · data API · JustWatch · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To pick provider short names for browse_titles and new_titles, or to list a country's streaming services.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "justwatch/providers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('justwatch/providers', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("justwatch/providers", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "justwatch/providers", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/justwatch/providers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `country` | string |  | ISO 3166-1 alpha-2 country whose catalog and offers are returned (US, DE, GB, BR, ...). A GraphQL argument on JustWatch, not a proxy property. Pattern: ^[A-Z]{2}$.  |
| `has_titles` | boolean |  | true keeps only providers that currently carry titles in the country.  |
| `include_addons` | boolean |  | true also lists add-on channels (Amazon/Apple channels) as top-level providers.  |
| `monetization_type` | string |  | Keep only providers offering this monetization type.  |

## Details

Every streaming provider (package) JustWatch tracks in a country, with the short name used as a filter key, monetization types, icon and bundled add-on channels.

### When to use

To pick provider short names for browse_titles and new_titles, or to list a country's streaming services.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/justwatch/providers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | ISO 3166-1 alpha-2 country whose catalog and offers are returned (US, DE, GB, BR, ...). A GraphQL argument on JustWatch, not a proxy property. Pattern: ^[A-Z]{2}$. |
| `has_titles` | boolean | No | true keeps only providers that currently carry titles in the country. |
| `include_addons` | boolean | No | true also lists add-on channels (Amazon/Apple channels) as top-level providers. |
| `monetization_type` | string | No | Keep only providers offering this monetization type. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 353,
  "country": "US",
  "observed_at_ms": 1797167835279,
  "providers": [
    {
      "addons": [],
      "clear_name": "Netflix",
      "has_titles": true,
      "icon_url": "https://images.justwatch.com/icon/207360008/s100/netflix.jpeg",
      "monetization_types": [
        "FLATRATE"
      ],
      "package_id": 8,
      "short_name": "nfx",
      "slug": "netflix",
      "technical_name": "netflix"
    }
  ]
}
```

### Notes

- Data comes from JustWatch through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/justwatch/providers.json`](../../../catalog/models/justwatch/providers.json) · Store page: https://www.sandbase.ai/model/justwatch/providers
