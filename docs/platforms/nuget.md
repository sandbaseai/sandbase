# NuGet API: 4 endpoints with pricing and code examples

Call 4 NuGet endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nuget/autocomplete-packages`](../models/nuget/autocomplete-packages.md) | Resolve a partial NuGet package name prefix into matching package IDs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nuget%2Fautocomplete-packages#inspect) |
| [`nuget/get-package`](../models/nuget/get-package.md) | Inspect a specific .NET package by package_id or nuget.org URL for its latest release, license, authors, target frameworks, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nuget%2Fget-package#inspect) |
| [`nuget/list-package-versions`](../models/nuget/list-package-versions.md) | Get the complete, lightweight version history of a .NET package without fetching full dependency metadata. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nuget%2Flist-package-versions#inspect) |
| [`nuget/search-packages`](../models/nuget/search-packages.md) | Find .NET packages on NuGet by keyword, owner, tag, or package type, with download counts and verified status. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nuget%2Fsearch-packages#inspect) |

## Quick start

[Preview `nuget/autocomplete-packages` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nuget%2Fautocomplete-packages) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nuget/autocomplete-packages", "prefix": "Newtonsoft"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
