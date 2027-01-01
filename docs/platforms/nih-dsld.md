# NIH DSLD API: 7 endpoints with pricing and code examples

Call 7 NIH DSLD endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`dsld-od-nih/brand-products`](../models/dsld-od-nih/brand-products.md) | List a brand's catalogue after finding the exact `brand_name` in search_labels or browse_brands. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dsld-od-nih%2Fbrand-products#inspect) |
| [`dsld-od-nih/browse-brands`](../models/dsld-od-nih/browse-brands.md) | Find how DSLD spells a brand before calling brand_products or search_labels with a `brand` filter. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dsld-od-nih%2Fbrowse-brands#inspect) |
| [`dsld-od-nih/browse-products`](../models/dsld-od-nih/browse-products.md) | Enumerate products alphabetically or by a word in the product name without full-text ranking; use search_labels for ingredient or brand… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dsld-od-nih%2Fbrowse-products#inspect) |
| [`dsld-od-nih/ingredient-groups`](../models/dsld-od-nih/ingredient-groups.md) | Search canonical supplement ingredient groups, label synonyms, and fact-sheet links from NIH DSLD by entering a search term and optional… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dsld-od-nih%2Fingredient-groups#inspect) |
| [`dsld-od-nih/label`](../models/dsld-od-nih/label.md) | You have a `dsld_id` (from search_labels, brand_products or browse_products) or a `https://dsld.od.nih.gov/label/{id}` URL and need… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dsld-od-nih%2Flabel#inspect) |
| [`dsld-od-nih/search-labels`](../models/dsld-od-nih/search-labels.md) | Search NIH dietary supplement labels by text query, brand, or ingredient name. Get product summaries, ingredient lists, claims, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dsld-od-nih%2Fsearch-labels#inspect) |
| [`dsld-od-nih/summary`](../models/dsld-od-nih/summary.md) | Discover the filter codes (product_type, supplement_form, target_group) and how many labels DSLD holds, or check data freshness. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dsld-od-nih%2Fsummary#inspect) |

## Quick start

[Preview `dsld-od-nih/brand-products` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=dsld-od-nih%2Fbrand-products) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dsld-od-nih/brand-products", "brand": "Nature'"'"'s Way"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
