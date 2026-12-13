# GitHub Labels API: pricing, parameters and code examples

`github/labels` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

The labels defined in a repository (name, color, description, whether GitHub-default), one page of up to 100.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/labels"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/labels', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("github/labels", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "github/labels", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/github/labels` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | HTTPS github.com/{owner}/{name} URL; deeper paths (issues, tree, ...) are accepted and reduced to the repository. Provide exactly one of repo or url. Pattern:…  |
| `page` | number |  | 1-based page; has_next in the response says whether page+1 exists.  |
| `repo` | string |  | Repository as `owner/name` (for example `firecrawl/firecrawl`), or the repository name when paired with `owner`. Provide `repo` (optionally with `owner`) or `url`. Pattern:…  |
| `owner` | string |  | Repository owner (user or organization), paired with `repo` as the repository name, for example `owner: "firecrawl"`, `repo: "firecrawl"`. Pattern: ^@?[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$.  |
| `per_page` | number |  | Records per page.  |

## Details

The GitHub Labels API returns the labels configured in a specific GitHub repository, including their names, hex colors, descriptions, and default status. It requires specifying the target repository using either a full repository URL or a repository name/slug, with optional parameters for pagination.

### Use cases

- List all issue and pull request labels defined for a repository to mirror them across other projects.
- Retrieve valid label names to query issue metrics using the github/issue-counts API.
- Audit repository configuration to verify standard triage labels and color schemes are applied.
- Export repository label metadata for documentation or reporting tools.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/labels" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `owner` | string | No | Repository owner (user or organization), paired with `repo` as the repository name, for example `owner: "firecrawl"`, `repo: "firecrawl"`. Pattern: ^@?[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$. |
| `page` | number | No | 1-based page; has_next in the response says whether page+1 exists. |
| `per_page` | number | No | Records per page. |
| `repo` | string | No | Repository as `owner/name` (for example `firecrawl/firecrawl`), or the repository name when paired with `owner`. Provide `repo` (optionally with `owner`) or `url`. Pattern: ^@?/?(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?/)?[A-Za-z0-9._-]{1,100}(?:\.git)?/?$. |
| `url` | string | No | HTTPS github.com/{owner}/{name} URL; deeper paths (issues, tree, ...) are accepted and reduced to the repository. Provide exactly one of repo or url. Pattern: ^(?:https?://)?(?:www\.)?github\.com/[A-Za-z0-9-]{1,39}/[A-Za-z0-9._-]{1,100}(?:[/?#].*)?$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "19d84d18d6028f6fe1979b72830a7b0263db3571c85c7cccc1380e95e8f087fd",
      "capability": "repositories/labels",
      "error": {
        "code": "missing_option",
        "message": "repositories/labels requires one of repo or url.",
        "status": 400
      },
      "feedbackRef": "a9ufCqWOIr8",
      "feedbackToken": "v1.WyIxOWQ4NGQxOGQ2MDI4ZjZmZTE5NzliNzI4MzBhN2IwMjYzZGIzNTcxYzg1YzdjY2NjMTM4MGU5NWU4ZjA4N2ZkIiwiZ2l0aHViLWNvbSIsInJlcG9zaXRvcmllcy9sYWJlbHMiLDE3OTcxODQ0MDBd.i...",
      "provider": "github-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | A list of capability execution results and status objects returned for the request. |
| `alexandria[].alexandriaId` | The unique internal identifier string for the execution call. |
| `alexandria[].capability` | The name of the capability executed, such as 'repositories/labels'. |
| `alexandria[].error` | An error object containing error details if the request failed validation or execution. |
| `alexandria[].error.code` | A short error identifier code, such as 'missing_option'. |
| `alexandria[].error.message` | A human-readable message describing why the request failed. |
| `alexandria[].error.status` | The HTTP status code associated with the error, such as 400. |
| `alexandria[].provider` | The backend service provider identifier, such as 'github-com'. |

### Notes

- You must supply either `url` or `repo` (optionally split into `owner` and `repo`); omitting both produces a `missing_option` 400 error.
- Pagination is controlled using `page` (1-based) and `per_page` (up to 100 items per page).
- Retrieved label names can be combined with [github/issue-counts](/apis/github/issue-counts) to track issue volume across categories.
- Data comes from GitHub and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/labels.json`](../../../catalog/models/github/labels.json) · Store page: https://www.sandbase.ai/model/github/labels
