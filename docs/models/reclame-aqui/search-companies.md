# Reclame Aqui Search Companies API: pricing, parameters and code examples

`reclame-aqui/search-companies` · data API · Reclame Aqui · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Start here to resolve a company's shortname and numeric id from a name or CNPJ before calling company, company_complaints or search_complaints.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "reclame-aqui/search-companies", "query": "magazine luiza"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('reclame-aqui/search-companies', {'query': 'magazine luiza'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("reclame-aqui/search-companies", {
  "query": "magazine luiza"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "reclame-aqui/search-companies", sandbase.Params{
	"query": "magazine luiza",
})
```

Same call via the path form: `POST /v1/api/reclame-aqui/search-companies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `size` | number |  | Maximum number of companies to return (default 10, at most 50).  |
| `query` | string | yes | Company name, brand, previous name or CNPJ (digits only or formatted).  |

## Details

Search Reclame Aqui company profiles by name, brand or CNPJ (search-service). Returns the profile shortname, numeric company id, CNPJ, reputation status and score, solution rate, 6-month complaint count, segment and location for each match; brands with several profiles (e.g. 'Magazine Luiza - Loja Online' vs 'Loja Fisica') come back as separate rows. An empty list is a legitimate no-match result.

### When to use

Start here to resolve a company's shortname and numeric id from a name or CNPJ before calling company, company_complaints or search_complaints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/reclame-aqui/search-companies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "magazine luiza"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Company name, brand, previous name or CNPJ (digits only or formatted). |
| `size` | number | No | Maximum number of companies to return (default 10, at most 50). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "companies": [
    {
      "city": "FRANCA",
      "cnpj": "47960950000121",
      "complaints_6m": 53479,
      "created": "2008-07-28T00:01:00",
      "id": "29266",
      "logo": "https://raichu-uploads.s3.amazonaws.com/logo_magazine-luiza-loja-online_asIky4.png",
      "main_segment": {
        "shortname": "varejo",
        "title": "Varejo"
      },
      "name": "Magazine Luiza - Loja Online",
      "reputation": "GREAT",
      "score": 8.2,
      "segment": {
        "shortname": "marketplaces",
        "title": "Marketplaces"
      },
      "shortname": "magazine-luiza-loja-online",
      "solved_rate": 89.6,
      "state": "SP",
      "url": "https://www.reclameaqui.com.br/empresa/magazine-luiza-loja-online/",
      "verified": false,
      "website": "http://www.magazineluiza.com.br"
    }
  ],
  "count": 10,
  "country": "BR",
  "language": "pt-BR",
  "observed_at_ms": 1797168192749,
  "query": "magazine luiza"
}
```

### Notes

- Data comes from Reclame Aqui through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/reclame-aqui/search-companies.json`](../../../catalog/models/reclame-aqui/search-companies.json) · Store page: https://www.sandbase.ai/model/reclame-aqui/search-companies
