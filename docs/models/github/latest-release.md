# GitHub Latest Release API: pricing, parameters and code examples

`github/latest-release` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

The latest published, non-prerelease, non-draft release of a repository with its release notes (Markdown body), tag, post date, author and downloadable assets.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/latest-release"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/latest-release', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("github/latest-release", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "github/latest-release", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/github/latest-release` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | HTTPS github.com/{owner}/{name} URL; deeper paths (issues, tree, ...) are accepted and reduced to the repository. Provide exactly one of repo or url. Pattern:…  |
| `repo` | string |  | Repository as `owner/name` (for example `firecrawl/firecrawl`), or the repository name when paired with `owner`. Provide `repo` (optionally with `owner`) or `url`. Pattern:…  |
| `owner` | string |  | Repository owner (user or organization), paired with `repo` as the repository name, for example `owner: "firecrawl"`, `repo: "firecrawl"`. Pattern: ^@?[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$.  |

## Details

The latest published, non-prerelease, non-draft release of a repository with its release notes (Markdown body), tag, post date, author and downloadable assets. found=false with release=null when the repository exists but has no published release.

### When to use

The latest published, non-prerelease, non-draft release of a repository with its release notes (Markdown body), tag, post date, author and downloadable assets. found=false with release=null when the repository exists but has no published release.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/latest-release" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `owner` | string | No | Repository owner (user or organization), paired with `repo` as the repository name, for example `owner: "firecrawl"`, `repo: "firecrawl"`. Pattern: ^@?[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$. |
| `repo` | string | No | Repository as `owner/name` (for example `firecrawl/firecrawl`), or the repository name when paired with `owner`. Provide `repo` (optionally with `owner`) or `url`. Pattern: ^@?/?(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?/)?[A-Za-z0-9._-]{1,100}(?:\.git)?/?$. |
| `url` | string | No | HTTPS github.com/{owner}/{name} URL; deeper paths (issues, tree, ...) are accepted and reduced to the repository. Provide exactly one of repo or url. Pattern: ^(?:https?://)?(?:www\.)?github\.com/[A-Za-z0-9-]{1,39}/[A-Za-z0-9._-]{1,100}(?:[/?#].*)?$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "found": true,
  "observed_at_ms": 1789441357342,
  "release": {
    "assets": [],
    "assets_count": 0,
    "author": {
      "avatar_url": "https://avatars.githubusercontent.com/u/257320934?v=4",
      "html_url": "https://github.com/rhys-firecrawl",
      "id": 257320934,
      "login": "rhys-firecrawl",
      "type": "User"
    },
    "body": "# Firecrawl v2.11.0\r\n \r\n## Improvements\r\n \r\n- **Firecrawl Research Index** — Added a specialized index for agentic AI/ML research: search across 3M+ arXiv pa...",
    "created_at": "2026-06-18T17:30:07Z",
    "draft": false,
    "id": 342004247,
    "name": "Firecrawl v2.11.0",
    "prerelease": false,
    "published_at": "2026-06-19T15:09:30Z",
    "source_url": "https://github.com/firecrawl/firecrawl/releases/tag/v2.11.0",
    "tag_name": "v2.11.0",
    "tarball_url": "https://api.github.com/repos/firecrawl/firecrawl/tarball/v2.11.0",
    "target_commitish": "main",
    "zipball_url": "https://api.github.com/repos/firecrawl/firecrawl/zipball/v2.11.0"
  },
  "repo": "firecrawl/firecrawl",
  "source_url": "https://github.com/firecrawl/firecrawl/releases/latest",
  "upstream_requests": 1
}
```

### Notes

- Data comes from GitHub and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/latest-release.json`](../../../catalog/models/github/latest-release.json) · Store page: https://www.sandbase.ai/model/github/latest-release
