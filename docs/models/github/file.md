# GitHub File API: pricing, parameters and code examples

`github/file` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

The text of one file in a public GitHub repository at a branch, tag or commit, given as a raw.githubusercontent.com URL, a github.com blob URL, or repo plus path (ref defaults to HEAD, the default branch).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/file"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/file', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("github/file", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "github/file", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/github/file` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `ref` | string |  | Branch, tag or commit SHA, with repo and path. Defaults to HEAD, the default branch.  |
| `url` | string |  | https://raw.githubusercontent.com/{owner}/{name}/{ref}/{path} or https://github.com/{owner}/{name}/blob/{ref}/{path}. The ref is one segment (branch, tag or SHA) or refs/heads/{branch}. Provide exactly one of url or…  |
| `path` | string |  | File path inside the repository, for example `skills/frontend-design/SKILL.md`.  |
| `repo` | string |  | Repository as `owner/name` (for example `anthropics/skills`), or the repository name when paired with `owner`. Requires path. Pattern:…  |
| `owner` | string |  | Repository owner (user or organization), paired with `repo` as the repository name, for example `owner: "firecrawl"`, `repo: "firecrawl"`. Pattern: ^@?[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$.  |

## Details

The text of one file in a public GitHub repository at a branch, tag or commit, given as a raw.githubusercontent.com URL, a github.com blob URL, or repo plus path (ref defaults to HEAD, the default branch). One ranged GET to raw.githubusercontent.com, which does not use the REST API's 60/hour quota. Returns at most the first 1 MiB: size_bytes is the full size and truncated marks a cut file, reported as partial. A binary or non-UTF-8 file fails with invalid_input (not_text); a missing file, ref or repository is not_found.

### When to use

The text of one file in a public GitHub repository at a branch, tag or commit, given as a raw.githubusercontent.com URL, a github.com blob URL, or repo plus path (ref defaults to HEAD, the default branch). One ranged GET to raw.githubusercontent.com, which does not use the REST API's 60/hour quota. Returns at most the first 1 MiB: size_bytes is the full size and truncated marks a cut file, reported as partial. A binary or non-UTF-8 file fails with invalid_input (not_text); a missing file, ref or repository is not_found.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/file" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `owner` | string | No | Repository owner (user or organization), paired with `repo` as the repository name, for example `owner: "firecrawl"`, `repo: "firecrawl"`. Pattern: ^@?[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$. |
| `path` | string | No | File path inside the repository, for example `skills/frontend-design/SKILL.md`. |
| `ref` | string | No | Branch, tag or commit SHA, with repo and path. Defaults to HEAD, the default branch. |
| `repo` | string | No | Repository as `owner/name` (for example `anthropics/skills`), or the repository name when paired with `owner`. Requires path. Pattern: ^@?/?(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?/)?[A-Za-z0-9._-]{1,100}(?:\.git)?/?$. |
| `url` | string | No | https://raw.githubusercontent.com/{owner}/{name}/{ref}/{path} or https://github.com/{owner}/{name}/blob/{ref}/{path}. The ref is one segment (branch, tag or SHA) or refs/heads/{branch}. Provide exactly one of url or repo with path. Pattern: ^(?:https?://)?(?:raw\.githubusercontent\.com/[^/?#\s]+/[^/?#\s]+//(?:www\.)?github\.com/[^/?#\s]+/[^/?#\s]+/(?:blob/raw)/)[^?#\s]+(?:[?#].*)?$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "content": ".DS_Store\n/node_modules/\n/dist/\n.env\n*.csv\ndump.rdb\n/mongo-data\napps/js-sdk/node_modules/\n\napps/api/.env.local\n\napps/test-suite/node_modules/\n\n\napps/test-sui...",
  "content_type": "text/plain; charset=utf-8",
  "observed_at_ms": 1792172213215,
  "path": ".gitignore",
  "ref": "386330419c6924cc5d733e59abca9b857241acc4",
  "repo": "firecrawl/firecrawl",
  "returned_bytes": 982,
  "size_bytes": 982,
  "source_url": "https://github.com/firecrawl/firecrawl/blob/386330419c6924cc5d733e59abca9b857241acc4/.gitignore",
  "truncated": false,
  "upstream_requests": 1,
  "url": "https://raw.githubusercontent.com/firecrawl/firecrawl/386330419c6924cc5d733e59abca9b857241acc4/.gitignore"
}
```

### Notes

- Data comes from GitHub and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/file.json`](../../../catalog/models/github/file.json) · Store page: https://www.sandbase.ai/model/github/file
