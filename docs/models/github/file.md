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

Returns the text contents of a single file from a public GitHub repository at a specific branch, tag, or commit. Requests require either a direct GitHub web or raw URL, or a repository identifier paired with a file path. Non-text or binary files trigger an error, and successful text payloads are capped at 1 MiB.

### Use cases

- Read project metadata files like package.json or pyproject.toml directly from a repository.
- Fetch README.md or markdown documentation to display or analyze file contents.
- Inspect workflow YAML files in .github/workflows/ at a specific branch or commit SHA.
- Retrieve configuration files from public repositories without cloning the full git tree.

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
      "alexandriaId": "5de31ecce98ee6c93c3a154d5d16204d782457b03c04db7d41e1e4143e9f1cff",
      "capability": "repositories/file",
      "error": {
        "code": "missing_option",
        "message": "repositories/file requires one of url or repo or path.",
        "status": 400
      },
      "feedbackRef": "awxVmFEVvlx",
      "feedbackToken": "v1.WyI1ZGUzMWVjY2U5OGVlNmM5M2MzYTE1NGQ1ZDE2MjA0ZDc4MjQ1N2IwM2MwNGRiN2Q0MWUxZTQxNDNlOWYxY2ZmIiwiZ2l0aHViLWNvbSIsInJlcG9zaXRvcmllcy9maWxlIiwxNzk3MTg0NDAwXQ.p2X...",
      "provider": "github-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique tracking identifier assigned to the request execution. |
| `alexandria[].capability` | Name of the capability executed, such as repositories/file. |
| `alexandria[].error.code` | Machine-readable error identifier indicating why the request failed. |
| `alexandria[].error.message` | Human-readable explanation of the validation or execution error. |
| `alexandria[].error.status` | HTTP status code associated with the error condition. |
| `alexandria[].feedbackRef` | Short reference code used to report issues or trace the execution. |
| `alexandria[].provider` | Source provider identifier for the target service, such as github-com. |

### Notes

- Supply either `url` (pointing to a github.com blob or raw.githubusercontent.com path) or both `repo` and `path`. The `ref` parameter defaults to the repository's default branch if omitted.
- Files larger than 1 MiB are returned truncated, while binary or non-UTF-8 encoded files fail with an invalid_input error.
- To find repository paths or names before retrieving files, use [github/search-repos](/apis/github/search-repos).
- Data comes from GitHub and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/file.json`](../../../catalog/models/github/file.json) · Store page: https://www.sandbase.ai/model/github/file
