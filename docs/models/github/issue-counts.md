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

This API returns exact issue counts for a GitHub repository filtered by issue state, excluding pull requests. It provides a total count for the target state as well as distinct counts for up to five specified labels. Requests require identifying the repository using either a GitHub URL or a repository name with an optional owner.

### Use cases

- Track open bug counts versus feature requests without including pull requests.
- Display label-specific issue metrics on team engineering dashboards.
- Monitor triaged versus untriaged issue backlogs across major milestones.
- Audit active support ticket volumes using issue labels across open-source repositories.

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
      "alexandriaId": "0e283ee1761668a6b707a956ca375eceae0d1fd15aa064a43b8a03aeb159a12c",
      "capability": "repositories/issue_counts",
      "error": {
        "code": "missing_option",
        "message": "repositories/issue_counts requires one of repo or url.",
        "status": 400
      },
      "feedbackRef": "aDguVu7ereT",
      "feedbackToken": "v1.WyIwZTI4M2VlMTc2MTY2OGE2YjcwN2E5NTZjYTM3NWVjZWFlMGQxZmQxNWFhMDY0YTQzYjhhMDNhZWIxNTlhMTJjIiwiZ2l0aHViLWNvbSIsInJlcG9zaXRvcmllcy9pc3N1ZV9jb3VudHMiLDE3OTcxOD...",
      "provider": "github-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing execution results, metadata, and status details for the request. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier for the request execution. |
| `alexandria[].capability` | Identifier string representing the endpoint function that ran, such as repositories/issue_counts. |
| `alexandria[].error.code` | Machine-readable error code string indicating the reason for failure. |
| `alexandria[].error.message` | Human-readable description explaining the missing input or validation error. |
| `alexandria[].error.status` | HTTP status code integer representing the outcome of the capability execution. |
| `alexandria[].feedbackRef` | Short tracking reference string associated with the execution result. |
| `alexandria[].feedbackToken` | Token string containing serialized and signed tracing metadata for the call. |
| `alexandria[].provider` | Identifier string for the upstream service provider targeted by the request. |

### Notes

- You must specify the target repository using either `repo` (as `owner/name` or paired with `owner`) or a full HTTPS `url`, but not both.
- The `labels` array accepts a maximum of 5 labels per request.
- Unlike the standard repository `open_issues_count` field on GitHub, this endpoint excludes pull requests from the issue counts.
- To view existing labels on a repository prior to requesting counts, query [github/labels](/apis/github/labels).
- Data comes from GitHub and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/issue-counts.json`](../../../catalog/models/github/issue-counts.json) · Store page: https://www.sandbase.ai/model/github/issue-counts
