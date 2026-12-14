# PyPI API: 8 endpoints with pricing and code examples

Call 8 PyPI endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`pypi/changelog`](../models/pypi/changelog.md) | Incrementally track everything that changes on PyPI: poll with the last seen serial. | about $0.01 per call |
| [`pypi/files`](../models/pypi/files.md) | Enumerate all files across all versions of a package (for mirroring, hash pinning or compatibility scans), or get the complete version… | about $0.01 per call |
| [`pypi/project`](../models/pypi/project.md) | Look up a Python package by name or pasted pypi.org URL: what it is, who posts it, which Python versions and dependencies it needs, which… | about $0.01 per call |
| [`pypi/provenance`](../models/pypi/provenance.md) | Verify where a specific wheel or sdist was built and published from (GitHub/GitLab Trusted Publishing) before trusting it. | about $0.01 per call |
| [`pypi/recent-releases`](../models/pypi/recent-releases.md) | Watch for new versions of a package, or discover what was just released or created on PyPI. | about $0.01 per call |
| [`pypi/release`](../models/pypi/release.md) | Check a specific version: dependency pins, Python compatibility, wheels/sdist available with hashes, whether it was yanked, and advisories… | about $0.01 per call |
| [`pypi/stats`](../models/pypi/stats.md) | Size PyPI as a whole or see which projects dominate its storage. | about $0.01 per call |
| [`pypi/user-projects`](../models/pypi/user-projects.md) | Find every package published or maintained by a given PyPI username (from a project's ownership or maintainer links). | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pypi/changelog"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
