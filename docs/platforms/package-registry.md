# Package Registry API: 12 endpoints with pricing and code examples

Call 12 Package Registry endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`package-registry/crate-dependents`](../models/package-registry/crate-dependents.md) | List crates that depend on a specified Rust crate, sorted from most to least downloaded. Provide a crate name or crates.io URL to inspect… | [$0.014395 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=package-registry%2Fcrate-dependents#inspect) |
| [`package-registry/crate-downloads`](../models/package-registry/crate-downloads.md) | Retrieve daily download counts for a specified Rust crate over the past 90 days across all versions. | [$0.001667 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=package-registry%2Fcrate-downloads#inspect) |
| [`package-registry/crate-rankings`](../models/package-registry/crate-rankings.md) | List top-ranked Rust crates from crates.io by all-time downloads, recent downloads, newest releases, or recent modifications. | [$0.007188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=package-registry%2Fcrate-rankings#inspect) |
| [`package-registry/docker-image`](../models/package-registry/docker-image.md) | Look up metadata, popularity metrics, and lifecycle timestamps for a specific public Docker Hub repository using its image name or URL. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=package-registry%2Fdocker-image#inspect) |
| [`package-registry/docker-publisher`](../models/package-registry/docker-publisher.md) | List public Docker Hub container repositories for a specified user or organization name, including download counts and star metrics. | [$0.018 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=package-registry%2Fdocker-publisher#inspect) |
| [`package-registry/docker-search`](../models/package-registry/docker-search.md) | Search public Docker Hub images matching a keyword query. Returns repository details including pull counts, star ratings, and official… | [$0.018 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=package-registry%2Fdocker-search#inspect) |
| [`package-registry/docker-tags`](../models/package-registry/docker-tags.md) | List image tags, digests, and architecture metadata for a Docker Hub repository. | [$0.014395 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=package-registry%2Fdocker-tags#inspect) |
| [`package-registry/gem-versions`](../models/package-registry/gem-versions.md) | List release history, download counts, SHA-256 hashes, and license metadata for a specific Ruby gem by name. | [$0.09 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=package-registry%2Fgem-versions#inspect) |
| [`package-registry/homebrew-rankings`](../models/package-registry/homebrew-rankings.md) | List the top installed Homebrew formulae and their installation share over a specified time window. | [$0.06 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=package-registry%2Fhomebrew-rankings#inspect) |
| [`package-registry/package-detail`](../models/package-registry/package-detail.md) | Get metadata, dependencies, license information, and release assets for a specific software package using its registry identifier and name. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=package-registry%2Fpackage-detail#inspect) |
| [`package-registry/pub-dev-search`](../models/package-registry/pub-dev-search.md) | Search for Dart and Flutter packages matching a keyword query. Returns package names, direct links, and registry rankings. | [$0.006 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=package-registry%2Fpub-dev-search#inspect) |
| [`package-registry/search`](../models/package-registry/search.md) | Search software packages across registries such as crates, rubygems, hex, and open_vsx using keywords and optional category filters. | [$0.016791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=package-registry%2Fsearch#inspect) |

## Quick start

[Preview `package-registry/crate-dependents` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=package-registry%2Fcrate-dependents) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "package-registry/crate-dependents", "name": "serde"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
