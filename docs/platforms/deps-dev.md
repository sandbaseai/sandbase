# deps.dev API: 9 endpoints with pricing and code examples

Call 9 deps.dev endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`deps/advisory`](../models/deps/advisory.md) | Expand an advisory id from `version.advisory_ids` or `dependencies`: what it is, how severe, which versions are affected and which fix it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=deps%2Fadvisory#inspect) |
| [`deps/dependencies`](../models/deps/dependencies.md) | See what a version pulls in transitively and how (which requirement led to which resolved version). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=deps%2Fdependencies#inspect) |
| [`deps/dependents`](../models/deps/dependents.md) | Get direct, indirect, and total downstream dependent counts for any package version by providing the package name, ecosystem, and optional… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=deps%2Fdependents#inspect) |
| [`deps/package`](../models/deps/package.md) | List the versions of a known package, find its default (latest) version, or check whether a version is deprecated. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=deps%2Fpackage#inspect) |
| [`deps/project`](../models/deps/project.md) | Assess the repository behind a package (`related_projects[].project_id` from `version`, or a pasted GitHub/GitLab/Bitbucket URL):… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=deps%2Fproject#inspect) |
| [`deps/requirements`](../models/deps/requirements.md) | Read what a version declares it needs (version ranges, dev/peer/optional groups, extras and environment markers) rather than what was… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=deps%2Frequirements#inspect) |
| [`deps/search`](../models/deps/search.md) | Find a package or repository by name or keyword across npm, PyPI, Go, Maven, Cargo, NuGet and RubyGems before calling `package`, `version`… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=deps%2Fsearch#inspect) |
| [`deps/version`](../models/deps/version.md) | Inspect a specific version: is it the default, deprecated, what licence, which advisories apply, is its provenance verified, which… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=deps%2Fversion#inspect) |
| [`deps/version-batch`](../models/deps/version-batch.md) | Look up many exact versions at once (a lockfile, a list of packages) instead of calling `version` repeatedly; pair with `dependents` for… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=deps%2Fversion-batch#inspect) |

## Quick start

[Preview `deps/advisory` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=deps%2Fadvisory) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deps/advisory", "id": "GHSA-gc5v-m9x4-r6x2"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
