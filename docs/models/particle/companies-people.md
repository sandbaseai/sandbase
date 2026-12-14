# Particle Companies People API: pricing, parameters and code examples

`particle/companies-people` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use to find executives and role holders at a company, or the marketing, brand and partnerships contacts a sponsorship conversation would go to.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/companies-people", "id": "nvidia"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/companies-people', {'id': 'nvidia'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/companies-people", {
  "id": "nvidia"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/companies-people", sandbase.Params{
	"id": "nvidia",
})
```

Same call via the path form: `POST /v1/api/particle/companies-people` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Company slug (for example nvidia), domain (nvidia.com), or id.  |
| `role` | string |  | Only people in this contact role class, the ones a sponsorship pitch would reach.  |
| `limit` | number |  | Maximum records to return.  |
| `title` | string |  | Case-insensitive substring of the role title, for example chief or founder.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `current_only` | string |  | Only people currently in a role there. Set false to include past roles.  |

## Details

Returns profile records of individuals affiliated with a specific company, ordered with current roles and most recent joiners first. Requests require a company identifier such as a slug, domain, or ID, with optional filters for current roles, role category, or job title substrings. Results include biographical details, role histories, and social or external reference links.

### Use cases

- Find executive leadership and board members associated with a specific organization.
- Identify marketing, brand, and partnership contacts to pitch for sponsorships.
- Retrieve historical and active employee lists using company domain or slug identifiers.
- Map corporate personnel to external identity profiles like LinkedIn, Wikidata, and Wikipedia.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/companies-people" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "nvidia"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Company slug (for example nvidia), domain (nvidia.com), or id. |
| `current_only` | string | No | Only people currently in a role there. Set false to include past roles. |
| `title` | string | No | Case-insensitive substring of the role title, for example chief or founder. |
| `role` | string | No | Only people in this contact role class, the ones a sponsorship pitch would reach. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "current_role": {
        "company": {
          "description": "Nvidia is a leading developer of graphics processing units. Traditionally, GPUs were used to enhance the experience on computing platforms, most notably in g...",
          "domain": "nvidia.com",
          "id": "nvidia.com",
          "image_url": "https://storage.googleapis.com/uploads.mongoosehq.com/tickers/NVDA_icon.png",
          "name": "Nvidia"
        },
        "is_current": true,
        "title": "Interim CEO; EVP & CFO"
      },
      "description": "American business executive; EVP & CFO of Nvidia since 2013, currently serving as Nvidia's interim CEO.",
      "detailed_description": "Colette Marie Kress is an American financial analyst and business executive who is the interim chief executive officer of Nvidia, while also serving as the c...",
      "external_links": [
        {
          "identifier": "in/colette-kress-22328346",
          "platform": {
            "display_name": "LinkedIn",
            "name": "linkedin",
            "type": "social_profile"
          },
          "url": "https://www.linkedin.com/in/colette-kress-22328346/"
        }
      ],
      "id": "5hZxew2706rRrUTnno53R6",
      "image_url": "https://cdn.particle.pro/headshots/3Kbhh6nw3qN9xljX6Gw7Oy5zvm5.jpg",
      "knowledge_graph_entity": {
        "id": "J4wDoBF1ElYnRTjW",
        "slug": "colette-kress",
        "wikipedia_url": "https://en.wikipedia.org/wiki/Colette_Kress"
      },
      "name": "Colette Kress",
      "roles": [
        {
          "company": {
            "description": "Nvidia is a leading developer of graphics processing units. Traditionally, GPUs were used to enhance the experience on computing platforms, most notably in g...",
            "domain": "nvidia.com",
            "id": "nvidia.com",
            "image_url": "https://storage.googleapis.com/uploads.mongoosehq.com/tickers/NVDA_icon.png",
            "name": "Nvidia"
          },
          "is_current": true
        }
      ],
      "slug": "colette-kress"
    }
  ],
  "has_more": true,
  "total": 116
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].id` | Unique identifier for the person record. |
| `data[].name` | Full name of the individual. |
| `data[].current_role.title` | Job title currently held by the person at the company. |
| `data[].current_role.is_current` | Boolean flag indicating whether the person currently occupies this role. |
| `data[].roles[].company.domain` | Web domain of the company associated with a past or current role. |
| `data[].external_links[].url` | URL to an external profile or reference page such as LinkedIn, X, or Wikipedia. |
| `data[].external_links[].platform.name` | Identifier for the platform hosting the external link, such as linkedin or wikidata. |
| `data[].knowledge_graph_entity.slug` | Identifier slug representing the person entity within the knowledge graph. |
| `cursor` | Opaque pagination string to pass into the next request to fetch the subsequent page. |
| `total` | Total number of people matching the query criteria across all pages. |

### Notes

- Identify companies using their unique ID, web domain (e.g., nvidia.com), or slug (e.g., nvidia).
- Pagination uses opaque cursor tokens returned in the `cursor` field; maintain identical filter parameters across paginated requests.
- Set `current_only` to 'false' as a string parameter if you need to include people who previously worked at the company.
- To look up companies before fetching staff lists, search using [particle/companies-search](/apis/particle/companies-search), or inspect individual profiles using [particle/people-profile](/apis/particle/people-profile).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/companies-people.json`](../../../catalog/models/particle/companies-people.json) · Store page: https://www.sandbase.ai/model/particle/companies-people
