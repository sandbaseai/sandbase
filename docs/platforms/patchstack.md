# Patchstack API: 5 endpoints with pricing and code examples

Call 5 Patchstack endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`patchstack/advisory`](../models/patchstack/advisory.md) | You have a Patchstack advisory URL or slug and need its full details. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=patchstack%2Fadvisory#inspect) |
| [`patchstack/cve-advisories`](../models/patchstack/cve-advisories.md) | You have a CVE id and need to know which WordPress plugin or theme it affects and which version fixes it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=patchstack%2Fcve-advisories#inspect) |
| [`patchstack/latest-advisories`](../models/patchstack/latest-advisories.md) | Get the latest WordPress vulnerability advisories for plugins, themes, and core. Filter by actively exploited status and paginate across… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=patchstack%2Flatest-advisories#inspect) |
| [`patchstack/product-vulnerabilities`](../models/patchstack/product-vulnerabilities.md) | You know a WordPress plugin or theme slug, or have a patchstack.com product or advisory URL, and need its vulnerability history or whether… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=patchstack%2Fproduct-vulnerabilities#inspect) |
| [`patchstack/search-advisories`](../models/patchstack/search-advisories.md) | You need WordPress advisories matching a name, keyword or vulnerability class. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=patchstack%2Fsearch-advisories#inspect) |

## Quick start

[Preview `patchstack/advisory` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=patchstack%2Fadvisory) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "patchstack/advisory", "advisory_slug": "wordpress-automatic-plugin-3-92-0-unauthenticated-arbitrary-sql-execution-vulnerability", "product_slug": "wp-automatic"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
