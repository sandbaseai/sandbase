# Particle Companies Competitors API: pricing, parameters and code examples

`particle/companies-competitors` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for a company's competitive set with the reason each one is on it, before comparing their podcast presence or advertising.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/companies-competitors", "id": "nvidia"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/companies-competitors', {'id': 'nvidia'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/companies-competitors", {
  "id": "nvidia"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/companies-competitors", sandbase.Params{
	"id": "nvidia",
})
```

Same call via the path form: `POST /v1/api/particle/companies-competitors` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Company slug (for example nvidia), domain (nvidia.com), or id.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

The Particle Companies Competitors API returns an ordered list of competitors for a specified company, ranked by prominence factors such as news coverage, market cap, and podcast appearances. Each competitor includes entity metadata, identifiers, and an explanation of the competitive relationship. Requests require a company identifier, which can be an internal ID, slug, or web domain.

### Use cases

- Assemble a company's competitive landscape alongside the business context behind each matchup.
- Map out peer groups for cross-company advertising comparisons using [particle/advertising-company-overview](/apis/particle/advertising-company-overview).
- Identify competing brands to benchmark podcast media presence and executive guest appearances.
- Enrich company research tools with normalized corporate identifiers like CIK, ticker, and Wikidata QID.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/companies-competitors" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "nvidia"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Company slug (for example nvidia), domain (nvidia.com), or id. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "company": {
        "description": "Amazon is the leading online retailer and marketplace for third party sellers. Retail related revenue represents approximately 74% of total, followed by Amaz...",
        "id": "31Ga4I2b7bDUPxYJEB6ra4",
        "identifiers": {
          "cik": "0001018724",
          "domain": "amazon.com",
          "entity": {
            "description": "Multinational conglomerate company",
            "id": "44RuOCAhNPr",
            "image_url": "https://upload.wikimedia.org/wikipedia/commons/4/4a/Amazon_icon.svg",
            "name": "Amazon.com",
            "slug": "amazon-com",
            "type": {
              "name": "Company",
              "slug": "company"
            },
            "wikipedia_url": "https://en.wikipedia.org/wiki/Amazon_(company)"
          },
          "qid": "Q133848906",
          "ticker": "AMZN"
        },
        "name": "Amazon.com, Inc.",
        "slug": "amazon-com",
        "updated_at": "2026-10-27T08:10:49.11507Z"
      },
      "competitive_basis": "Compete in AI infrastructure as hyperscalers. AWS develops custom Trainium and Inferentia chips for AI training and inference, plus offers cloud services com..."
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | Opaque pagination cursor string to pass in subsequent requests to retrieve the next page of results. |
| `has_more` | Boolean flag indicating whether additional pages of competitor records exist. |
| `data[].competitive_basis` | Text explanation describing the specific products, markets, or operations where the companies compete. |
| `data[].company.id` | Unique internal string identifier for the competing company. |
| `data[].company.name` | Display name of the competing company. |
| `data[].company.identifiers.domain` | Primary web domain of the competing company. |
| `data[].company.identifiers.ticker` | Stock market ticker symbol for publicly traded competitors. |
| `data[].company.identifiers.cik` | Ten-digit Central Index Key assigned to the company by the SEC. |
| `data[].company.identifiers.entity.wikipedia_url` | URL to the Wikipedia page for the competing entity. |
| `data[].company.updated_at` | ISO 8601 timestamp indicating when the competitor company record was last updated. |

### Notes

- The required `id` parameter accepts a Particle company ID, a slug (such as `nvidia`), or a company domain (such as `nvidia.com`).
- Pagination is handled using the opaque `cursor` string and the `has_more` boolean; repeat all initial request parameters when fetching the next page.
- Use [particle/companies-search](/apis/particle/companies-search) if you need to resolve ambiguous company names to valid IDs or slugs before querying.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/companies-competitors.json`](../../../catalog/models/particle/companies-competitors.json) · Store page: https://www.sandbase.ai/model/particle/companies-competitors
