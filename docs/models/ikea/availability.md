# IKEA Availability API: pricing, parameters and code examples

`ikea/availability` · data API · IKEA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Per-store stock and home-delivery or click-and-collect availability of an IKEA article in any IKEA market on www.ikea.com, with store names, quantities and restock dates.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Per-store stock and home-delivery or click-and-collect availability of an IKEA article in any IKEA market on www.ikea.com, with store names, quantities and restock dates. Pass a product URL (www.ikea.com or a regional domain), or country and article_number; an optional postcode adds the delivery price and delivery dates IKEA quotes for it.

### When to use

Per-store stock and home-delivery or click-and-collect availability of an IKEA article in any IKEA market on www.ikea.com, with store names, quantities and restock dates. Pass a product URL (www.ikea.com or a regional domain), or country and article_number; an optional postcode adds the delivery price and delivery dates IKEA quotes for it.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "article_number": "00263850",
  "complete": true,
  "continuation": null,
  "delivery_availability": {
    "available_for_click_collect": true,
    "available_for_home_delivery": true,
    "click_collect_in_range": true,
    "delivery_currency": null,
    "delivery_date_from": null,
    "delivery_date_to": null,
    "delivery_price": null,
    "earliest_delivery_date": null,
    "home_delivery_in_range": true,
    "postcode": null,
    "stock_status": "HIGH_IN_STOCK"
  },
  "language": "nl",
  "market": "NL",
  "observed_at_ms": 1793276529997,
  "postcode": null,
  "records": [
    {
      "available_for_cash_carry": true,
      "available_for_click_collect": true,
      "city": "Son",
      "in_range": true,
      "quantity": 92,
      "restock_earliest_date": null,
      "restock_latest_date": null,
      "restock_quantity": null,
      "stock_status": "HIGH_IN_STOCK",
      "store_id": "087",
      "store_name": "IKEA Eindhoven",
      "updated_at": "2026-10-29T11:51:36.000Z"
    }
  ],
  "source_url": "https://api.salesitem.ingka.com/availabilities/ru/nl?itemNos=00263850&expand=StoresList,Restocks,SalesLocations"
}
```

### Notes

- Data comes from IKEA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ikea/availability.json`](../../../catalog/models/ikea/availability.json) · Store page: https://www.sandbase.ai/model/ikea/availability
