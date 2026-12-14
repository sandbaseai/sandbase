# IKEA Safety Documents API: pricing, parameters and code examples

`ikea/safety-documents` · data API · IKEA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read IKEA product safety warnings and links to assembly or care PDFs in any IKEA market on www.ikea.com (/{country}/{language}/ storefronts such as /us/en/, /gb/en/, /de/de/, /ae/ar/ or /jp/ja/).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ikea/safety-documents", "url": "https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ikea/safety-documents', {'url': 'https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ikea/safety-documents", {
  "url": "https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ikea/safety-documents", sandbase.Params{
	"url": "https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/",
})
```

Same call via the path form: `POST /v1/api/ikea/safety-documents` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical IKEA product URL on www.ikea.com for a supported /{country}/{language}/ market, or the same path on a regional IKEA domain (ikea.nl/p/..., www.ikea.be/fr/p/..., ikea.de/de/de/p/...), which is normalized to…  |

## Details

This API retrieves safety warning notices and direct URLs to product PDF documents, including assembly manuals and care guides, for products across international IKEA storefronts. It requires a canonical or regional IKEA product page URL as input. The API returns document metadata and text warnings without downloading the contents of the linked PDF files.

### Use cases

- Attaching direct assembly manual PDF links to customer order confirmation emails.
- Displaying mandatory tip-over and anchor safety warnings on furniture resale platforms.
- Auditing product catalog items for required regional compliance disclosures.
- Archiving official IKEA instruction manuals by product article number.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ikea/safety-documents" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical IKEA product URL on www.ikea.com for a supported /{country}/{language}/ market, or the same path on a regional IKEA domain (ikea.nl/p/..., www.ikea.be/fr/p/..., ikea.de/de/de/p/...), which is normalized to www.ikea.com. No query or fragment. Pattern: ^(?:https://www\.ikea\.com/(?:ae/(?:ar/en)/at/(?:de/en)/au/en/be/(?:en/fr/nl)/bh/(?:ar/en)/ca/(?:en/fr)/ch/(?:de/en/fr/it)/cl/es/co/es/cz/(?:cs/en)/de/(?:de/en)/dk/da/ee/(?:en/et/ru)/eg/(?:ar/en)/es/(?:ca/en/es/eu/gl)/fi/(?:en/fi/sv)/fr/fr/gb/en/hr/hr/hu/hu/ie/en/il/he/in/en/it/it/jo/(?:ar/en)/jp/(?:en/ja)/kr/(?:en/ko)/kw/(?:ar/en)/lt/(?:en/lt/ru)/lv/(?:en/lv/ru)/ma/(?:ar/en/fr)/mx/(?:en/es)/my/(?:en/ms)/nl/(?:en/nl)/no/(?:en/no)/nz/en/om/(?:ar/en)/ph/en/pl/pl/pt/(?:en/pt)/qa/(?:ar/en)/ro/ro/rs/sr/sa/(?:ar/en)/se/(?:en/sv)/sg/en/si/sl/sk/sk/th/(?:en/th)/us/(?:en/es))//https://(?:www\.)?ikea\.(?:ae/at/be/bh/ca/ch/cl/co\.il/co\.jp/co\.nz/co\.th/co\.uk/com\.au/com\.co/com\.eg/com\.mx/com\.my/com\.sg/cz/de/dk/ee/eg/fi/fr/hr/hu/ie/in/it/jo/jp/kr/lt/lv/ma/mx/nl/no/om/ph/pl/pt/qa/ro/rs/sa/se/sg/si/sk/us)/(?:[a-z]{2}/){0,2})p/[a-z0-9]+(?:-[a-z0-9]+)*-s?[0-9]{8}/$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "complete": false,
  "continuation": null,
  "currency": "USD",
  "delivery_availability": null,
  "language": "en",
  "market": "US",
  "observed_at_ms": 1797167831637,
  "records": [
    {
      "article_number": "205.220.46",
      "documents": [
        {
          "label": "BILLY Bookcase 205.220.46",
          "url": "https://www.ikea.com/us/en/assembly_instructions/billy-bookcase-white__AA-2289108-3-100.pdf"
        }
      ],
      "safety": "WARNING! Tipping hazard – this product must be securely anchored. Use suitable screws and plugs for your home. If you are uncertain, seek professional advice."
    }
  ],
  "source_url": "https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/",
  "store_stock": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `records[].article_number` | The standard 8-digit IKEA product identification number formatted with separating dots. |
| `records[].safety` | The textual product safety advisory or hazard warning, such as anchoring requirements. |
| `records[].documents[].label` | The display name of the linked document, typically including the product name and article number. |
| `records[].documents[].url` | The direct HTTPS link to the hosted assembly or instruction PDF on the IKEA domain. |
| `market` | The two-letter ISO country code representing the regional IKEA market parsed from the URL. |
| `language` | The two-letter ISO language code of the localized product listing. |
| `observed_at_ms` | The Unix timestamp in milliseconds indicating when the data was retrieved. |
| `source_url` | The canonical product page URL that was evaluated. |

### Notes

- The input URL must be a valid IKEA product link matching the regex format without URL parameters or fragments.
- Document files are linked as external PDFs; document bodies and binary contents are not returned.
- For product material compositions and fabric cleaning instructions, use the [ikea/materials-care](/apis/ikea/materials-care) API.
- To look up other color, size, or style configurations for an item, refer to the [ikea/variants](/apis/ikea/variants) API.
- Data comes from IKEA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ikea/safety-documents.json`](../../../catalog/models/ikea/safety-documents.json) · Store page: https://www.sandbase.ai/model/ikea/safety-documents
