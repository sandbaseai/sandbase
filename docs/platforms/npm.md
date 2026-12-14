# npm API: 9 endpoints with pricing and code examples

Call 9 npm endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`npm/get-download-range`](../models/npm/get-download-range.md) | Chart or trend a package's downloads day by day; periods up to 18 months per request. | about $0.01 per call |
| [`npm/get-downloads`](../models/npm/get-downloads.md) | Compare popularity of a few packages or get the weekly/monthly/yearly download total of one; use `get_download_range` for a daily series. | about $0.01 per call |
| [`npm/get-package`](../models/npm/get-package.md) | Look up an npm package by name or pasted npmjs.com URL: what it is, who maintains it, which versions exist and which tag points where. | about $0.01 per call |
| [`npm/get-package-version`](../models/npm/get-package-version.md) | Resolve exactly what `name@version` (or `name@latest`, `name@next`) installs: its dependencies, engines, tarball and integrity hash. | about $0.01 per call |
| [`npm/get-version-downloads`](../models/npm/get-version-downloads.md) | See which versions of a package are actually installed this week (major-version adoption, whether a deprecated line is still in use). | about $0.01 per call |
| [`npm/list-dependents`](../models/npm/list-dependents.md) | Find who uses a package (recent adopters, plugins, wrappers); the total dependents count is in `search_packages` results. | about $0.01 per call |
| [`npm/list-owner-packages`](../models/npm/list-owner-packages.md) | List everything a maintainer or an organization posts; provide exactly one of `user` or `org`. | about $0.01 per call |
| [`npm/search-packages`](../models/npm/search-packages.md) | Find npm packages by words, keyword, author or scope before looking one up by name; the registry returns up to 250 hits per page and… | about $0.01 per call |
| [`npm/suggest-packages`](../models/npm/suggest-packages.md) | Resolve a partial or misspelled package name to real package names quickly; use `search_packages` for full result pages. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "npm/get-download-range", "package": "express"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
