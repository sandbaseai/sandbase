# French Company Search Search Near Point API: pricing, parameters and code examples

`recherche-entreprises/search-near-point` · data API · Recherche d'entreprises · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Local market mapping: which companies operate establishments around an address or coordinates, e.g.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "recherche-entreprises/search-near-point", "lat": 10, "long": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('recherche-entreprises/search-near-point', {'lat': 10, 'long': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("recherche-entreprises/search-near-point", {
  "lat": 10,
  "long": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "recherche-entreprises/search-near-point", sandbase.Params{
	"lat": 10,
	"long": 10,
})
```

Same call via the path form: `POST /v1/api/recherche-entreprises/search-near-point` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `lat` | number | yes | Latitude (WGS84) of the centre point.  |
| `long` | number | yes | Longitude (WGS84) of the centre point.  |
| `page` | number |  | Page number (1-based). Pass `next_page` from the previous answer. page * per_page may not exceed 10,000.  |
| `per_page` | number |  | Results per page, 1-25 (API cap).  |
| `naf_codes` | array |  | Main activity of the legal unit, NAF rév. 2 / APE codes such as 70.10Z (7010Z accepted); any of them matches. The API applies it to the unit, not to the establishment in the radius (each matching establishment reports…  |
| `radius_km` | number |  | Search radius in km, up to 50.  |
| `naf_sections` | array |  | NAF sections of the main activity: A agriculture, B mining, C manufacturing, D energy, E water/waste, F construction, G wholesale/retail trade, H transport, I accommodation/food, J information/communication, K…  |
| `sort_by_size` | boolean |  | true: order by company size (number of establishments) instead of relevance.  |

## Details

French legal units with at least one establishment within a radius (up to 50 km) of a point, optionally filtered by the unit's NAF activity code or section. Each result is the full company record plus the establishments that fall in the radius (address, coordinates, activity, headcount band, status). 10 per page by default (25 max), `next_page` continues; at most 10,000 results.

### When to use

Local market mapping: which companies operate establishments around an address or coordinates, e.g. restaurant companies (56.10A) within 1 km of a site, or groups whose head-office activity (70.10Z) has offices in a business district.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/recherche-entreprises/search-near-point" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"lat": 10, "long": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `lat` | number | Yes | Latitude (WGS84) of the centre point. |
| `long` | number | Yes | Longitude (WGS84) of the centre point. |
| `naf_codes` | array<string> | No | Main activity of the legal unit, NAF rév. 2 / APE codes such as 70.10Z (7010Z accepted); any of them matches. The API applies it to the unit, not to the establishment in the radius (each matching establishment reports its own naf_code). |
| `naf_sections` | array<string> | No | NAF sections of the main activity: A agriculture, B mining, C manufacturing, D energy, E water/waste, F construction, G wholesale/retail trade, H transport, I accommodation/food, J information/communication, K finance/insurance, L real estate, M professional/scientific/technical (incl. head offices 70.10Z), N administrative support, O public administration, P education, Q health/social, R arts/recreation, S other services, T households, U extraterritorial. |
| `page` | number | No | Page number (1-based). Pass `next_page` from the previous answer. page * per_page may not exceed 10,000. |
| `per_page` | number | No | Results per page, 1-25 (API cap). |
| `radius_km` | number | No | Search radius in km, up to 50. |
| `sort_by_size` | boolean | No | true: order by company size (number of establishments) instead of relevance. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "next_page": null,
  "notice": "Source: API Recherche d'entreprises (DINUM, annuaire-entreprises.data.gouv.fr), compiled from INSEE Sirene, INPI RNE and other French public registers; Licen...",
  "observed_at_ms": 1797150601541,
  "page": 1,
  "per_page": 10,
  "results": [],
  "source_url": "https://recherche-entreprises.api.gouv.fr/near_point?lat=10&long=10&radius=5&page=1&per_page=10",
  "total_pages": 0,
  "total_results": 0
}
```

### Notes

- Data comes from French Company Search through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/recherche-entreprises/search-near-point.json`](../../../catalog/models/recherche-entreprises/search-near-point.json) · Store page: https://www.sandbase.ai/model/recherche-entreprises/search-near-point
