# IKEA Availability API: pricing, parameters and code examples

`ikea/availability` · data API · IKEA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Per-store stock and home-delivery or click-and-collect availability of an IKEA article in any IKEA market on www.ikea.com, with store names, quantities and restock dates.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ikea/availability"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ikea/availability', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ikea/availability", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ikea/availability", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/ikea/availability` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | IKEA product URL on www.ikea.com or a regional IKEA domain. Use instead of country and article_number. Pattern:…  |
| `country` | string |  | Two-letter IKEA market country code, e.g. nl, de, gb, us (case-insensitive). Pattern: ^[A-Za-z]{2}$.  |
| `language` | string |  | Storefront language, e.g. en for /nl/en/. Defaults to the language the market's regional domain opens in (nl for NL, de for DE, fr for FR). Pattern: ^[A-Za-z]{2}$.  |
| `postcode` | string |  | Optional delivery postcode, e.g. 1012 AB, 10115 or SW1A 1AA. Pattern: ^[A-Za-z0-9 -]+$.  |
| `article_number` | string |  | IKEA article number, e.g. 00263850, 002.638.50, or s39440593 for a combination. Pattern: ^[sS]?[0-9]{3}\.?[0-9]{3}\.?[0-9]{2}$.  |

## Details

This API returns in-store inventory levels, restock dates, and home-delivery or click-and-collect availability for IKEA products across global markets. Queries require either an IKEA product URL or a two-letter country code paired with an article number. You can optionally provide a postal code to retrieve localized delivery estimates and fulfillment options.

### Use cases

- Checking real-time stock counts and restock dates across all IKEA stores in a specific country.
- Verifying home delivery and click-and-collect availability for a given customer postal code.
- Monitoring stock levels across regional markets to detect product shortages.
- Powering purchase planning tools by displaying local fulfillment options alongside product pages.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ikea/availability" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `article_number` | string | No | IKEA article number, e.g. 00263850, 002.638.50, or s39440593 for a combination. Pattern: ^[sS]?[0-9]{3}\.?[0-9]{3}\.?[0-9]{2}$. |
| `country` | string | No | Two-letter IKEA market country code, e.g. nl, de, gb, us (case-insensitive). Pattern: ^[A-Za-z]{2}$. |
| `language` | string | No | Storefront language, e.g. en for /nl/en/. Defaults to the language the market's regional domain opens in (nl for NL, de for DE, fr for FR). Pattern: ^[A-Za-z]{2}$. |
| `postcode` | string | No | Optional delivery postcode, e.g. 1012 AB, 10115 or SW1A 1AA. Pattern: ^[A-Za-z0-9 -]+$. |
| `url` | string | No | IKEA product URL on www.ikea.com or a regional IKEA domain. Use instead of country and article_number. Pattern: ^(?:https://www\.ikea\.com/(?:ae/(?:ar/en)/at/(?:de/en)/au/en/be/(?:en/fr/nl)/bh/(?:ar/en)/ca/(?:en/fr)/ch/(?:de/en/fr/it)/cl/es/co/es/cz/(?:cs/en)/de/(?:de/en)/dk/da/ee/(?:en/et/ru)/eg/(?:ar/en)/es/(?:ca/en/es/eu/gl)/fi/(?:en/fi/sv)/fr/fr/gb/en/hr/hr/hu/hu/ie/en/il/he/in/en/it/it/jo/(?:ar/en)/jp/(?:en/ja)/kr/(?:en/ko)/kw/(?:ar/en)/lt/(?:en/lt/ru)/lv/(?:en/lv/ru)/ma/(?:ar/en/fr)/mx/(?:en/es)/my/(?:en/ms)/nl/(?:en/nl)/no/(?:en/no)/nz/en/om/(?:ar/en)/ph/en/pl/pl/pt/(?:en/pt)/qa/(?:ar/en)/ro/ro/rs/sr/sa/(?:ar/en)/se/(?:en/sv)/sg/en/si/sl/sk/sk/th/(?:en/th)/us/(?:en/es))//https://(?:www\.)?ikea\.(?:ae/at/be/bh/ca/ch/cl/co\.il/co\.jp/co\.nz/co\.th/co\.uk/com\.au/com\.co/com\.eg/com\.mx/com\.my/com\.sg/cz/de/dk/ee/eg/fi/fr/hr/hu/ie/in/it/jo/jp/kr/lt/lv/ma/mx/nl/no/om/ph/pl/pt/qa/ro/rs/sa/se/sg/si/sk/us)/(?:[a-z]{2}/){0,2})p/[a-z0-9]+(?:-[a-z0-9]+)*-s?[0-9]{8}/$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "70a5da174a492fbc96d7b4f854d16d61edf40e94daa97eaefa930571a45da527",
      "capability": "products/availability",
      "error": {
        "code": "missing_option",
        "message": "products/availability requires one of url or country or article_number.",
        "status": 400
      },
      "feedbackRef": "aqED94eH8rn",
      "feedbackToken": "v1.WyI3MGE1ZGExNzRhNDkyZmJjOTZkN2I0Zjg1NGQxNmQ2MWVkZjQwZTk0ZGFhOTdlYWVmYTkzMDU3MWE0NWRhNTI3IiwiaWtlYS1jb20iLCJwcm9kdWN0cy9hdmFpbGFiaWxpdHkiLDE3OTcxNjc4MzBd.9...",
      "provider": "ikea-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing execution responses and status payloads for the query. |
| `alexandria[].alexandriaId` | Unique hex-encoded string identifying the execution record. |
| `alexandria[].capability` | The specific capability invoked by the request, such as products/availability. |
| `alexandria[].provider` | Target domain identifier for the request, such as ikea-com. |
| `alexandria[].error.code` | Machine-readable error label indicating why a request failed, such as missing_option. |
| `alexandria[].error.message` | Text description explaining the error condition and required parameters. |
| `alexandria[].error.status` | HTTP status code integer representing the result of the capability call. |
| `alexandria[].feedbackToken` | Token string generated to associate issue reporting with this specific request execution. |

### Notes

- You must provide either the product `url` or both `country` and `article_number` to execute an availability check.
- Article numbers accept 8-digit codes formatted with or without dots (for example, 00263850 or 002.638.50), as well as combination codes prefixed with 's'.
- To look up other sizes, colors, or component product IDs before querying inventory, use [ikea/variants](/apis/ikea/variants).
- Data comes from IKEA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ikea/availability.json`](../../../catalog/models/ikea/availability.json) · Store page: https://www.sandbase.ai/model/ikea/availability
