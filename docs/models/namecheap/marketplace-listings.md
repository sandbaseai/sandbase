# Namecheap Marketplace Listings API: pricing, parameters and code examples

`namecheap/marketplace-listings` · data API · Namecheap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

See which registered names on a keyword are for sale and at what asking price.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API retrieves aftermarket domain listings across Spaceship seller hub and BrandStore for a specified second-level domain (SLD). It accepts a label or domain name along with optional limits and marketplace source filters, returning active pricing models such as buy-it-now, minimum offer, and lease-to-own terms. Each listing includes direct URLs for initiating purchases or offers on the marketplace.

### Use cases

- Check whether domains matching a specific brand keyword are currently listed for resale across supported marketplaces.
- Extract direct purchase and negotiation links to automate domain acquisition workflows.
- Identify flexible financing options by reviewing available lease-to-own installment schedules.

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

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of marketplace listings returned in the current response. |
| `total_count` | The total number of available listings matching the query. |
| `observed_at_ms` | Unix timestamp in milliseconds indicating when the marketplace data was retrieved. |
| `listings[].domain` | The full domain name offered for sale, including both the SLD and TLD. |
| `listings[].entry_points.buy_it_now` | Direct URL to add the domain to a shopping cart for immediate purchase. |
| `listings[].seller_hub.min_offer.amount` | The minimum acceptable offer amount for buyer negotiations. |
| `listings[].seller_hub.lease_to_own.installment_cycles` | The total count of periodic payment cycles required to complete the lease-to-own contract. |
| `listings[].seller_hub.lease_to_own.installment_amount.amount` | The payment amount charged per cycle under the lease-to-own agreement. |
| `listings[].sale_page_enabled` | Boolean flag indicating whether a dedicated landing sale page is active for the listing. |

### Notes

- If a full domain name is passed to `sld`, it is automatically stripped down to its first label before searching.
- When no marketplace listings exist for the queried keyword, the API returns an empty `listings` array with a `count` of 0.
- To check standard registration availability for unlisted names, use [namecheap/check-domains](/apis/namecheap/check-domains), or browse expiry inventory via [namecheap/auctions](/apis/namecheap/auctions).
- Data comes from Namecheap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/namecheap/marketplace-listings.json`](../../../catalog/models/namecheap/marketplace-listings.json) · Store page: https://www.sandbase.ai/model/namecheap/marketplace-listings
