# Namecheap Marketplace Listings API: pricing, parameters and code examples

`namecheap/marketplace-listings` · data API · Namecheap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

See which registered names on a keyword are for sale and at what asking price.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "namecheap/marketplace-listings", "sld": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('namecheap/marketplace-listings', {'sld': 'coffee'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("namecheap/marketplace-listings", {
  "sld": "coffee"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "namecheap/marketplace-listings", sandbase.Params{
	"sld": "coffee",
})
```

Same call via the path form: `POST /v1/api/namecheap/marketplace-listings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sld` | string | yes | Second-level label, e.g. "coffee"; a full domain is accepted and reduced to its first label. Pattern: ^[A-Za-z0-9](?:[A-Za-z0-9-]{0,62})(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]{0,62}))*$.  |
| `limit` | number |  | Limit.  |
| `sources` | array |  | Sources.  |

## Details

Aftermarket marketplace listings (Spaceship seller hub and BrandStore) for a second-level label as shown in namecheap.com's domain search: buy-it-now, minimum offer and lease-to-own prices with their marketplace entry URLs.

### When to use

See which registered names on a keyword are for sale and at what asking price. An empty list is a valid answer.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/namecheap/marketplace-listings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"sld": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Limit. |
| `sld` | string | Yes | Second-level label, e.g. "coffee"; a full domain is accepted and reduced to its first label. Pattern: ^[A-Za-z0-9](?:[A-Za-z0-9-]{0,62})(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]{0,62}))*$. |
| `sources` | array<string> | No | Sources. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 46,
  "listings": [
    {
      "brand_store": null,
      "display_name": "Coffee.Show",
      "domain": "coffee.show",
      "entry_points": {
        "buy_it_now": "https://www.spaceship.com/marketplace/add-to-cart/marketplacedomainid/ab657234-203d-45ae-a0bf-60c132f65f05",
        "lease_to_own": "https://www.spaceship.com/marketplace/add-to-cart-lto/marketplacedomainid/ab657234-203d-45ae-a0bf-60c132f65f05/",
        "make_an_offer": "https://www.spaceship.com/domain-search/?query=coffee.show&beast=false&offer=true",
        "view": "https://www.spaceship.com/domain-search/?query=coffee.show&tab=domains"
      },
      "response_status": "Complete",
      "sale_page_enabled": true,
      "seller_hub": {
        "buy_it_now": null,
        "description": null,
        "display_name": "Coffee.Show",
        "entry_points": {
          "buy_it_now": "https://www.spaceship.com/marketplace/add-to-cart/marketplacedomainid/ab657234-203d-45ae-a0bf-60c132f65f05",
          "lease_to_own": "https://www.spaceship.com/marketplace/add-to-cart-lto/marketplacedomainid/ab657234-203d-45ae-a0bf-60c132f65f05/",
          "make_an_offer": "https://www.spaceship.com/domain-search/?query=coffee.show&beast=false&offer=true",
          "view": "https://www.spaceship.com/domain-search/?query=coffee.show&tab=domains"
        },
        "keywords": null,
        "lease_to_own": null,
        "logo_url": null,
        "min_offer": {
          "amount": 100,
          "currency": "USD",
          "original_amount": 100
        }
      },
      "sld": "coffee",
      "tld": "show"
    }
  ],
  "observed_at_ms": 1797167841813,
  "sld": "coffee",
  "total_count": 46,
  "truncated": false
}
```

### Notes

- Data comes from Namecheap through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/namecheap/marketplace-listings.json`](../../../catalog/models/namecheap/marketplace-listings.json) · Store page: https://www.sandbase.ai/model/namecheap/marketplace-listings
