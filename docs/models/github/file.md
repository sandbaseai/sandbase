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

This API retrieves the text content and size metadata for a single file in a public GitHub repository. Requests require either a direct GitHub file or raw URL, or a repository identifier paired with a relative file path. If no branch, tag, or commit reference is specified, it defaults to HEAD.

### Use cases

- Fetching repository documentation such as README.md or LICENSE files for display in external tools.
- Reading project manifests like package.json, Cargo.toml, or requirements.txt without cloning the repository.
- Inspecting source code files at a specific pinned commit SHA for audit and review workflows.
- Checking workflow configurations or CI definitions across public projects discovered via [github/search-repos](/apis/github/search-repos).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/file" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"path": "README.md", "repo": "avelino/awesome-go"}'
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
  "content": "# Awesome Go\n\n<a href=\"https://awesome-go.com/\"><img align=\"right\" src=\"https://github.com/avelino/awesome-go/raw/main/tmpl/assets/logo.png\" alt=\"awesome-go\"...",
  "content_type": "text/plain; charset=utf-8",
  "observed_at_ms": 1797262175191,
  "path": "README.md",
  "ref": "HEAD",
  "repo": "avelino/awesome-go",
  "returned_bytes": 436551,
  "size_bytes": 436551,
  "source_url": "https://github.com/avelino/awesome-go/blob/HEAD/README.md",
  "truncated": false,
  "upstream_requests": 1,
  "url": "https://raw.githubusercontent.com/avelino/awesome-go/HEAD/README.md"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `content` | The text content of the file, limited to the first 1 MiB. |
| `content_type` | The MIME type and character encoding header returned for the file. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the file was fetched. |
| `path` | The relative file path inside the repository. |
| `ref` | The git branch, tag, commit SHA, or default HEAD reference requested. |
| `repo` | The target repository formatted as owner/name. |
| `returned_bytes` | The number of bytes included in the content field. |
| `size_bytes` | The total size of the file in bytes. |
| `truncated` | True if the file exceeded the 1 MiB limit and only partial content was returned. |
| `url` | The raw file URL on raw.githubusercontent.com. |

### Notes

- Supply either url or repo with path; providing both or neither will result in a validation error.
- Files are capped at 1 MiB; when truncated is true, returned_bytes will be less than size_bytes.
- Binary files or non-UTF-8 text files cannot be read and return an invalid_input error.
- Data comes from GitHub and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/file.json`](../../../catalog/models/github/file.json) · Store page: https://www.sandbase.ai/model/github/file
