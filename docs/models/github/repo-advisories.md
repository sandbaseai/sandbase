# GitHub Repo Advisories API: pricing, parameters and code examples

`github/repo-advisories` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Published security advisories of one GitHub repository (its Security > Advisories tab) by owner/name or URL, or one of them by GHSA id or github.com/{owner}/{name}/security/advisories/GHSA-...

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/repo-advisories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/repo-advisories', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("github/repo-advisories", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "github/repo-advisories", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/github/repo-advisories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | github.com repository URL, its /security/advisories page, or one advisory's URL (which selects that advisory). Pattern: ^(?:https?://)?(?:www\.)?github\.com/[A-Za-z0-9-]{1,39}/[A-Za-z0-9._-]{1,100}(?:[/?#].*)?$.  |
| `repo` | string |  | Repository as `owner/name` (for example `firecrawl/firecrawl`), or the repository name when paired with `owner`. Provide `repo` (optionally with `owner`) or `url`. Pattern:…  |
| `sort` | string |  | Sort.  |
| `owner` | string |  | Repository owner (user or organization), paired with `repo` as the repository name, for example `owner: "firecrawl"`, `repo: "firecrawl"`. Pattern: ^@?[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$.  |
| `cursor` | string |  | next_cursor from the previous page. Pattern: ^[A-Za-z0-9+/=%_-]+$.  |
| `ghsa_id` | string |  | GHSA id, for example GHSA-jfh8-c2jp-5v3q. Pattern: ^[Gg][Hh][Ss][Aa](?:-[23456789cfghjmpqrvwxCFGHJMPQRVWX]{4}){3}$.  |
| `per_page` | number |  | Per page.  |
| `direction` | string |  | Direction.  |

## Details

Published security advisories of one GitHub repository (its Security > Advisories tab) by owner/name or URL, or one of them by GHSA id or github.com/{owner}/{name}/security/advisories/GHSA-... URL: summary, markdown description, severity, CVSS v3/v4, CWEs, affected packages with vulnerable ranges and patched versions (including ecosystems the global database does not cover), credits, publisher and dates. Cursor-paged, newest published first by default. Covers maintainer-published advisories that never reach OSV.dev or the global database. An unknown repository or advisory is not_found.

### When to use

Published security advisories of one GitHub repository (its Security > Advisories tab) by owner/name or URL, or one of them by GHSA id or github.com/{owner}/{name}/security/advisories/GHSA-... URL: summary, markdown description, severity, CVSS v3/v4, CWEs, affected packages with vulnerable ranges and patched versions (including ecosystems the global database does not cover), credits, publisher and dates. Cursor-paged, newest published first by default. Covers maintainer-published advisories that never reach OSV.dev or the global database. An unknown repository or advisory is not_found.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/repo-advisories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | next_cursor from the previous page. Pattern: ^[A-Za-z0-9+/=%_-]+$. |
| `direction` | string | No | Direction. |
| `ghsa_id` | string | No | GHSA id, for example GHSA-jfh8-c2jp-5v3q. Pattern: ^[Gg][Hh][Ss][Aa](?:-[23456789cfghjmpqrvwxCFGHJMPQRVWX]{4}){3}$. |
| `owner` | string | No | Repository owner (user or organization), paired with `repo` as the repository name, for example `owner: "firecrawl"`, `repo: "firecrawl"`. Pattern: ^@?[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$. |
| `per_page` | number | No | Per page. |
| `repo` | string | No | Repository as `owner/name` (for example `firecrawl/firecrawl`), or the repository name when paired with `owner`. Provide `repo` (optionally with `owner`) or `url`. Pattern: ^@?/?(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?/)?[A-Za-z0-9._-]{1,100}(?:\.git)?/?$. |
| `sort` | string | No | Sort. |
| `url` | string | No | github.com repository URL, its /security/advisories page, or one advisory's URL (which selects that advisory). Pattern: ^(?:https?://)?(?:www\.)?github\.com/[A-Za-z0-9-]{1,39}/[A-Za-z0-9._-]{1,100}(?:[/?#].*)?$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "advisories": [
    {
      "credits": [],
      "cve_id": "CVE-2025-59532",
      "cvss_v3": null,
      "cvss_v4": {
        "score": 8.6,
        "vector_string": "CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:P/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N"
      },
      "cwes": [],
      "description": "Due to a bug in the sandbox configuration logic, Codex CLI could treat a model-generated `cwd` as the sandbox’s writable root, including paths outside of the...",
      "ghsa_id": "GHSA-w5fx-fh39-j5rw",
      "html_url": "https://github.com/openai/codex/security/advisories/GHSA-w5fx-fh39-j5rw",
      "identifiers": [
        {
          "type": "GHSA",
          "value": "GHSA-w5fx-fh39-j5rw"
        }
      ],
      "packages": [
        {
          "ecosystem": "npm",
          "first_patched_version": "0.39.0",
          "name": "@openai/codex",
          "vulnerable_functions": [],
          "vulnerable_version_range": "0.2.0 <= 0.38.0"
        }
      ],
      "published_at": "2025-09-19T00:24:10Z",
      "publisher": "fouad-openai",
      "severity": "high",
      "state": "published",
      "summary": "Sandbox bypass due to bug in path configuration logic",
      "updated_at": "2025-09-22T20:07:26Z",
      "withdrawn_at": null
    }
  ],
  "attribution": "GitHub Advisory Database (https://github.com/advisories), licensed CC BY 4.0",
  "count": 1,
  "ghsa_id": null,
  "license": "CC-BY-4.0",
  "next_cursor": null,
  "observed_at_ms": 1792789824000,
  "repo": "openai/codex",
  "source_url": "https://github.com/openai/codex/security/advisories?state=published",
  "upstream_requests": 1
}
```

### Notes

- Data comes from GitHub and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/repo-advisories.json`](../../../catalog/models/github/repo-advisories.json) · Store page: https://www.sandbase.ai/model/github/repo-advisories
