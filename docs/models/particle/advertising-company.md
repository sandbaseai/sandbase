# Particle Advertising Company API: pricing, parameters and code examples

`particle/advertising-company` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use for the company record behind a sponsor, an entity or a companies/search hit.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-company", "id": "nvidia"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-company', {'id': 'nvidia'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-company", {
  "id": "nvidia"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-company", sandbase.Params{
	"id": "nvidia",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-company` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Company slug (for example nvidia), domain (nvidia.com), or id.  |

## Details

The Particle Advertising Company API returns a single company record containing descriptive details, standard industry identifiers, and verified external web links. It accepts a company identifier such as an internal ID, domain name, or slug.

### Use cases

- Resolve a sponsor identifier from an ad campaign into a standardized company entity.
- Map a company's web domain or slug to financial and knowledge base identifiers like CIK, ticker, and Wikidata QID.
- Display company overview metadata including description, official logo, and social profile links.
- Look up the underlying entity record corresponding to a search hit from the companies search endpoint.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-company" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "nvidia"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Company slug (for example nvidia), domain (nvidia.com), or id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "description": "Nvidia is a leading developer of graphics processing units. Traditionally, GPUs were used to enhance the experience on computing platforms, most notably in g...",
  "external_links": [
    {
      "identifier": "nvidia.com",
      "platform": {
        "display_name": "Website Domain",
        "name": "domain",
        "type": "website"
      },
      "url": "https://nvidia.com"
    }
  ],
  "id": "3CensCwu5G2oKCFgPrNf89",
  "identifiers": {
    "cik": "0001045810",
    "domain": "nvidia.com",
    "entity": {
      "description": "AI company",
      "id": "44RuOBDhphH",
      "image_url": "https://cdn.particle.pro/url/media/kge/m/09rh_/4e39a3c9940a5674fa394aeccae839791424adc98086fd900be0de40735efc8e",
      "name": "Nvidia",
      "slug": "nvidia",
      "type": {
        "name": "Company",
        "slug": "company"
      },
      "wikipedia_url": "https://en.wikipedia.org/wiki/Nvidia"
    },
    "qid": "Q182477",
    "ticker": "NVDA"
  },
  "image_url": "https://cdn.particle.pro/tickers/NVDA_icon.png",
  "name": "Nvidia",
  "slug": "nvidia",
  "updated_at": "2026-09-06T07:23:35.752263Z"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | The unique internal identifier string for the company. |
| `name` | The official commercial name of the company. |
| `slug` | The URL-safe string slug representing the company. |
| `description` | A text summary describing the company and its primary business activities. |
| `image_url` | The absolute URL pointing to the company's icon or logo image. |
| `identifiers.cik` | The 10-digit Central Index Key assigned to the company by the SEC. |
| `identifiers.ticker` | The stock ticker symbol associated with the company. |
| `identifiers.qid` | The Wikidata entity identifier for the company. |
| `external_links[].url` | The direct URL to the company's external profile, domain, or regulatory filing page. |
| `updated_at` | The ISO 8601 UTC timestamp indicating when the company profile was last updated. |

### Notes

- The required `id` parameter accepts a unique internal ID, domain name (e.g., `nvidia.com`), or company slug (e.g., `nvidia`).
- This endpoint returns static entity data; to view ad spend and podcast campaign footprints, use [particle/advertising-company-overview](/apis/particle/advertising-company-overview).
- To find an entity's slug or ID starting from free text, use [particle/companies-search](/apis/particle/companies-search).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-company.json`](../../../catalog/models/particle/advertising-company.json) · Store page: https://www.sandbase.ai/model/particle/advertising-company
