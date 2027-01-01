# 21st.dev UI Component Registry API: 3 endpoints with pricing and code examples

Call 3 21st.dev UI Component Registry endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`www-21st/get-component`](../models/www-21st/get-component.md) | Get metadata for a specific 21st.dev UI component by URL or slug. Retrieve author details, description, framework compatibility, and… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=www-21st%2Fget-component#inspect) |
| [`www-21st/list-categories`](../models/www-21st/list-categories.md) | Use to discover valid category slugs for search_components. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=www-21st%2Flist-categories#inspect) |
| [`www-21st/search-components`](../models/www-21st/search-components.md) | Start here to discover 21st.dev UI components and obtain username/slug identifiers for get_component. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=www-21st%2Fsearch-components#inspect) |

## Quick start

[Preview `www-21st/get-component` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=www-21st%2Fget-component) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "www-21st/get-component", "component": "alwkala/button"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
