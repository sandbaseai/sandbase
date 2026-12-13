# GitHub Issue Counts API: pricing, parameters and code examples

`github/issue-counts` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Exact issue counts for a repository (pull requests excluded, unlike the repository's open_issues_count): the total for the given state plus one count per requested label, from GitHub's issue search.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/issue-counts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/issue-counts', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("github/issue-counts", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "github/issue-counts", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/github/issue-counts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | HTTPS github.com/{owner}/{name} URL; deeper paths (issues, tree, ...) are accepted and reduced to the repository. Provide exactly one of repo or url. Pattern:…  |
| `repo` | string |  | Repository as `owner/name` (for example `firecrawl/firecrawl`), or the repository name when paired with `owner`. Provide `repo` (optionally with `owner`) or `url`. Pattern:…  |
| `owner` | string |  | Repository owner (user or organization), paired with `repo` as the repository name, for example `owner: "firecrawl"`, `repo: "firecrawl"`. Pattern: ^@?[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$.  |
| `state` | string |  | Issue state to match.  |
| `labels` | array |  | Labels to count separately, one search each.  |

## Details

Exact issue counts for a repository (pull requests excluded, unlike the repository's open_issues_count): the total for the given state plus one count per requested label, from GitHub's issue search. Makes 1 + labels.length search requests; at most 5 labels per call because GitHub allows 10 keyless searches per minute per IP.

### When to use

Exact issue counts for a repository (pull requests excluded, unlike the repository's open_issues_count): the total for the given state plus one count per requested label, from GitHub's issue search. Makes 1 + labels.length search requests; at most 5 labels per call because GitHub allows 10 keyless searches per minute per IP.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/issue-counts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `labels` | array<string> | No | Labels to count separately, one search each. |
| `owner` | string | No | Repository owner (user or organization), paired with `repo` as the repository name, for example `owner: "firecrawl"`, `repo: "firecrawl"`. Pattern: ^@?[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$. |
| `repo` | string | No | Repository as `owner/name` (for example `firecrawl/firecrawl`), or the repository name when paired with `owner`. Provide `repo` (optionally with `owner`) or `url`. Pattern: ^@?/?(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?/)?[A-Za-z0-9._-]{1,100}(?:\.git)?/?$. |
| `state` | string | No | Issue state to match. |
| `url` | string | No | HTTPS github.com/{owner}/{name} URL; deeper paths (issues, tree, ...) are accepted and reduced to the repository. Provide exactly one of repo or url. Pattern: ^(?:https?://)?(?:www\.)?github\.com/[A-Za-z0-9-]{1,39}/[A-Za-z0-9._-]{1,100}(?:[/?#].*)?$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "ab711a8abf800b8c65088d3b0ca437ac809853c2ee6f50c4c5562a46e4177da6",
      "capability": "repositories/issue_counts",
      "error": {
        "code": "missing_option",
        "message": "repositories/issue_counts requires one of repo or url.",
        "status": 400
      },
      "feedbackRef": "aouoAEhjIqq",
      "feedbackToken": "v1.WyJhYjcxMWE4YWJmODAwYjhjNjUwODhkM2IwY2E0MzdhYzgwOTg1M2MyZWU2ZjUwYzRjNTU2MmE0NmU0MTc3ZGE2IiwiZ2l0aHViLWNvbSIsInJlcG9zaXRvcmllcy9pc3N1ZV9jb3VudHMiLDE3OTcxMj...",
      "provider": "github-com"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from GitHub through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/issue-counts.json`](../../../catalog/models/github/issue-counts.json) · Store page: https://www.sandbase.ai/model/github/issue-counts
