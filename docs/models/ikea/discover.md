# IKEA Discover API: pricing, parameters and code examples

`ikea/discover` · data API · IKEA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Discover product cards on the first page of an IKEA category in any IKEA market on www.ikea.com (/{country}/{language}/ storefronts such as /us/en/, /gb/en/, /de/de/, /ae/ar/ or /jp/ja/), with prices in that market's…

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ikea/discover", "url": "https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ikea/discover', {'url': 'https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ikea/discover", {
  "url": "https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ikea/discover", sandbase.Params{
	"url": "https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/",
})
```

Same call via the path form: `POST /v1/api/ikea/discover` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical IKEA category URL on www.ikea.com for a supported /{country}/{language}/ market, or the same path on a regional IKEA domain (ikea.nl/p/..., www.ikea.be/fr/p/..., ikea.de/de/de/p/...), which is normalized to…  |

## Details

Discover product cards on the first page of an IKEA category in any IKEA market on www.ikea.com (/{country}/{language}/ storefronts such as /us/en/, /gb/en/, /de/de/, /ae/ar/ or /jp/ja/), with prices in that market's currency. Partial collection only; no filtering or pagination. Follow a returned product URL for detail.

### When to use

Discover product cards on the first page of an IKEA category in any IKEA market on www.ikea.com (/{country}/{language}/ storefronts such as /us/en/, /gb/en/, /de/de/, /ae/ar/ or /jp/ja/), with prices in that market's currency. Partial collection only; no filtering or pagination. Follow a returned product URL for detail.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ikea/discover" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical IKEA category URL on www.ikea.com for a supported /{country}/{language}/ market, or the same path on a regional IKEA domain (ikea.nl/p/..., www.ikea.be/fr/p/..., ikea.de/de/de/p/...), which is normalized to www.ikea.com. No query or fragment. Pattern: ^(?:https://www\.ikea\.com/(?:ae/(?:ar/en)/at/(?:de/en)/au/en/be/(?:en/fr/nl)/bh/(?:ar/en)/ca/(?:en/fr)/ch/(?:de/en/fr/it)/cl/es/co/es/cz/(?:cs/en)/de/(?:de/en)/dk/da/ee/(?:en/et/ru)/eg/(?:ar/en)/es/(?:ca/en/es/eu/gl)/fi/(?:en/fi/sv)/fr/fr/gb/en/hr/hr/hu/hu/ie/en/il/he/in/en/it/it/jo/(?:ar/en)/jp/(?:en/ja)/kr/(?:en/ko)/kw/(?:ar/en)/lt/(?:en/lt/ru)/lv/(?:en/lv/ru)/ma/(?:ar/en/fr)/mx/(?:en/es)/my/(?:en/ms)/nl/(?:en/nl)/no/(?:en/no)/nz/en/om/(?:ar/en)/ph/en/pl/pl/pt/(?:en/pt)/qa/(?:ar/en)/ro/ro/rs/sr/sa/(?:ar/en)/se/(?:en/sv)/sg/en/si/sl/sk/sk/th/(?:en/th)/us/(?:en/es))//https://(?:www\.)?ikea\.(?:ae/at/be/bh/ca/ch/cl/co\.il/co\.jp/co\.nz/co\.th/co\.uk/com\.au/com\.co/com\.eg/com\.mx/com\.my/com\.sg/cz/de/dk/ee/eg/fi/fr/hr/hu/ie/in/it/jo/jp/kr/lt/lv/ma/mx/nl/no/om/ph/pl/pt/qa/ro/rs/sa/se/sg/si/sk/us)/(?:[a-z]{2}/){0,2})cat/[a-z0-9]+(?:-[a-z0-9]+)*/$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "52e60a603f4a934622f0559fd51b0a75dd662f0f1b4bdb4909cc93f714e1f081",
      "capability": "products/discover",
      "error": {
        "code": "invalid_option",
        "message": "ikea-com/discover: data/url must match pattern \"^(?:https://www\\.ikea\\.com/(?:ae/(?:ar|en)|at/(?:de|en)|au/en|be/(?:en|fr|nl)|bh/(?:ar|en)|ca/(?:en|fr)|ch/(?...",
        "status": 400
      },
      "feedbackRef": "a1e4bHsQgG9",
      "feedbackToken": "v1.WyI1MmU2MGE2MDNmNGE5MzQ2MjJmMDU1OWZkNTFiMGE3NWRkNjYyZjBmMWI0YmRiNDkwOWNjOTNmNzE0ZTFmMDgxIiwiaWtlYS1jb20iLCJwcm9kdWN0cy9kaXNjb3ZlciIsMTc5NzE2NzgzMF0.aPqgEj...",
      "provider": "ikea-com"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from IKEA through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ikea/discover.json`](../../../catalog/models/ikea/discover.json) · Store page: https://www.sandbase.ai/model/ikea/discover
