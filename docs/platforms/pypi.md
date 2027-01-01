# PyPI API: 8 endpoints with pricing and code examples

Call 8 PyPI endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`pypi/changelog`](../models/pypi/changelog.md) | Incrementally track everything that changes on PyPI: poll with the last seen serial. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pypi%2Fchangelog#inspect) |
| [`pypi/files`](../models/pypi/files.md) | Enumerate all files across all versions of a package (for mirroring, hash pinning or compatibility scans), or get the complete version… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pypi%2Ffiles#inspect) |
| [`pypi/project`](../models/pypi/project.md) | Look up a Python package by name or pasted pypi.org URL: what it is, who posts it, which Python versions and dependencies it needs, which… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pypi%2Fproject#inspect) |
| [`pypi/provenance`](../models/pypi/provenance.md) | Verify where a specific wheel or sdist was built and published from (GitHub/GitLab Trusted Publishing) before trusting it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pypi%2Fprovenance#inspect) |
| [`pypi/recent-releases`](../models/pypi/recent-releases.md) | Watch for new versions of a package, or discover what was just released or created on PyPI. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pypi%2Frecent-releases#inspect) |
| [`pypi/release`](../models/pypi/release.md) | Check a specific version: dependency pins, Python compatibility, wheels/sdist available with hashes, whether it was yanked, and advisories… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pypi%2Frelease#inspect) |
| [`pypi/stats`](../models/pypi/stats.md) | Size PyPI as a whole or see which projects dominate its storage. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pypi%2Fstats#inspect) |
| [`pypi/user-projects`](../models/pypi/user-projects.md) | Find every package published or maintained by a given PyPI username (from a project's ownership or maintainer links). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pypi%2Fuser-projects#inspect) |

## Quick start

[Preview `pypi/changelog` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=pypi%2Fchangelog) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pypi/changelog"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
