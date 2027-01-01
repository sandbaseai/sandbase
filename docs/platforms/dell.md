# Dell API: 5 endpoints with pricing and code examples

Call 5 Dell endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`dell/manual-chapter`](../models/dell/manual-chapter.md) | After support_documents gave you a book_id and a guid, read a chapter; use the returned toc to find the guid of 'Keyboard', 'External… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dell%2Fmanual-chapter#inspect) |
| [`dell/search-products`](../models/dell/search-products.md) | Search Dell storefronts by keyword to retrieve product listings, offer IDs, stock availability, customer ratings, and hardware… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dell%2Fsearch-products#inspect) |
| [`dell/support-documents`](../models/dell/support-documents.md) | Given a support product code (from support_search) or a shop platform code (from search_products, lowercased), list the owner's manual,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dell%2Fsupport-documents#inspect) |
| [`dell/support-search`](../models/dell/support-search.md) | Turn a model number or product name (PB16250, XPS 13 9310, Latitude 5550) into a support product code such as dell-pro-pb16250-laptop. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dell%2Fsupport-search#inspect) |
| [`dell/tech-specs`](../models/dell/tech-specs.md) | Get technical specifications for Dell products by offer ID and locale. Retrieve categorized line items for processors, displays, ports,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dell%2Ftech-specs#inspect) |

## Quick start

[Preview `dell/manual-chapter` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=dell%2Fmanual-chapter) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dell/manual-chapter", "book_id": "dellpro16plus_pb-16250_om", "guid": "guid-f4d96b7c-8a4a-4f24-8b88-1f81d17905bb", "product_code": "dell-pro-pb16250-laptop"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
