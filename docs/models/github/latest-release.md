# GitHub Latest Release API: pricing, parameters and code examples

`github/latest-release` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

The latest published, non-prerelease, non-draft release of a repository with its release notes (Markdown body), tag, post date, author and downloadable assets.

## Pricing

- **$0.01 per call** (USD)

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

Returns the latest published, non-prerelease, non-draft release for a specified GitHub repository, including release notes, tag name, publication timestamp, author details, and attached download assets. Requests require identifying the repository using either a combination of `owner` and `repo`, a single `repo` string formatted as `owner/name`, or a direct repository `url`. If a repository exists but has no published releases, the API returns a response indicating the release was not found.

### Use cases

- Checking for the most recent stable software version to automate update checks in desktop applications.
- Fetching direct download URLs for compiled binary assets during deployment or installation scripts.
- Displaying the Markdown changelog of the latest release inside an application dashboard or documentation site.
- Monitoring a third-party dependency for new official production releases.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "6a8ddead7907ab7cba64200101555a16cda892500fab3b8f073657f1947dc53a",
      "capability": "repositories/latest_release",
      "error": {
        "code": "missing_option",
        "message": "repositories/latest_release requires one of repo or url.",
        "status": 400
      },
      "feedbackRef": "aSzTlZa3r3h",
      "feedbackToken": "v1.WyI2YThkZGVhZDc5MDdhYjdjYmE2NDIwMDEwMTU1NWExNmNkYTg5MjUwMGZhYjNiOGYwNzM2NTdmMTk0N2RjNTNhIiwiZ2l0aHViLWNvbSIsInJlcG9zaXRvcmllcy9sYXRlc3RfcmVsZWFzZSIsMTc5Nz...",
      "provider": "github-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of response objects containing capability metadata and operation results or errors. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier assigned to the processed request execution. |
| `alexandria[].capability` | Identifier of the specific repository endpoint executed, such as `repositories/latest_release`. |
| `alexandria[].error` | Object containing error details when a request fails validation or processing. |
| `alexandria[].error.code` | Machine-readable string categorizing the failure, such as `missing_option`. |
| `alexandria[].error.message` | Human-readable explanation of why the request failed. |
| `alexandria[].error.status` | HTTP status code corresponding to the error, such as 400 for bad requests. |
| `alexandria[].feedbackRef` | Short reference identifier string for the transaction. |
| `alexandria[].provider` | Name of the upstream service provider handling the query, such as `github-com`. |

### Notes

- You must supply either `repo` (optionally split with `owner`) or a full GitHub `url`; omitting both results in a 400 `missing_option` error.
- Deeper paths passed to `url` (such as issues, pull requests, or tree branches) are automatically truncated to the base repository path.
- Prereleases and draft releases are ignored by this endpoint; to browse historical releases or draft status, use [github/releases](/apis/github/releases).
- Data comes from GitHub and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/latest-release.json`](../../../catalog/models/github/latest-release.json) · Store page: https://www.sandbase.ai/model/github/latest-release
