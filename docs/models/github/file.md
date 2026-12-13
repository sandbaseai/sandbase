# GitHub File API: pricing, parameters and code examples

`github/file` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.002 per call · **Modes:** sync

The text of one file in a public GitHub repository at a branch, tag or commit, given as a raw.githubusercontent.com URL, a github.com blob URL, or repo plus path (ref defaults to HEAD, the default branch).

## Pricing

- **$0.002 per call** (USD)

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "7ba15c4a3c82d3abf67bc7c2b82a9adb8a77935b69c9883894e7d7ca7d34d9ce",
      "capability": "repositories/file",
      "error": {
        "code": "missing_option",
        "message": "repositories/file requires one of url or repo or path.",
        "status": 400
      },
      "feedbackRef": "a3EV5zDAz4v",
      "feedbackToken": "v1.WyI3YmExNWM0YTNjODJkM2FiZjY3YmM3YzJiODJhOWFkYjhhNzc5MzViNjljOTg4Mzg5NGU3ZDdjYTdkMzRkOWNlIiwiZ2l0aHViLWNvbSIsInJlcG9zaXRvcmllcy9maWxlIiwxNzk3MTI4MzA3XQ.2To...",
      "provider": "github-com"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from GitHub through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/file.json`](../../../catalog/models/github/file.json) · Store page: https://www.sandbase.ai/model/github/file
