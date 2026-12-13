# GitHub Advisory API: pricing, parameters and code examples

`github/advisory` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

One GitHub Advisory Database record by GHSA id, CVE id or github.com/advisories URL: type (reviewed, unreviewed or malware), severity, CVSS v3 and v4, the EPSS exploit probability and percentile, CWE ids with names,…

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/advisory"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/advisory', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("github/advisory", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "github/advisory", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/github/advisory` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | https://github.com/advisories/GHSA-..., the api.github.com/advisories URL, or a repository security advisory URL (looked up in the global database by its GHSA id). Pattern:…  |
| `cve_id` | string |  | CVE id, for example CVE-2021-44228. Pattern: ^[Cc][Vv][Ee]-\d{4}-\d{4,19}$.  |
| `ghsa_id` | string |  | GHSA id, for example GHSA-jfh8-c2jp-5v3q. Pattern: ^[Gg][Hh][Ss][Aa](?:-[23456789cfghjmpqrvwxCFGHJMPQRVWX]{4}){3}$.  |

## Details

This API retrieves a single vulnerability record from the GitHub Advisory Database using a GHSA identifier, a CVE identifier, or a GitHub advisory URL. The returned record contains advisory classifications, CVSS v3/v4 metrics, EPSS exploit likelihood scores, affected package versions, and patched releases. At least one lookup parameter—cve_id, ghsa_id, or url—must be supplied.

### Use cases

- Look up affected package ranges and first patched versions for a known CVE identifier.
- Retrieve EPSS exploit probabilities and CVSS severity scores for a GHSA advisory.
- Inspect vulnerable functions and developer remediation credits for automated dependency audits.
- Resolve a repository or web advisory URL into standardized vulnerability metadata and CWE classifications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/advisory" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cve_id` | string | No | CVE id, for example CVE-2021-44228. Pattern: ^[Cc][Vv][Ee]-\d{4}-\d{4,19}$. |
| `ghsa_id` | string | No | GHSA id, for example GHSA-jfh8-c2jp-5v3q. Pattern: ^[Gg][Hh][Ss][Aa](?:-[23456789cfghjmpqrvwxCFGHJMPQRVWX]{4}){3}$. |
| `url` | string | No | https://github.com/advisories/GHSA-..., the api.github.com/advisories URL, or a repository security advisory URL (looked up in the global database by its GHSA id). Pattern: ^(?:https?://)?(?:www\./api\.)?github\.com/(?:advisories/[A-Za-z0-9-]{1,39}/[A-Za-z0-9._-]{1,100}/security/advisories)/[Gg][Hh][Ss][Aa](?:-[23456789cfghjmpqrvwxCFGHJMPQRVWX]{4}){3}/?(?:[?#].*)?$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "401514f5d73a1520306173ef62a5c0dad323c298176d4e96fbc946b6f71f7453",
      "capability": "repositories/advisory",
      "error": {
        "code": "missing_option",
        "message": "repositories/advisory requires one of ghsa_id or cve_id or url.",
        "status": 400
      },
      "feedbackRef": "a06wtb0Psgt",
      "feedbackToken": "v1.WyI0MDE1MTRmNWQ3M2ExNTIwMzA2MTczZWY2MmE1YzBkYWQzMjNjMjk4MTc2ZDRlOTZmYmM5NDZiNmY3MWY3NDUzIiwiZ2l0aHViLWNvbSIsInJlcG9zaXRvcmllcy9hZHZpc29yeSIsMTc5NzE4NDQwMF...",
      "provider": "github-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing response metadata, execution details, and result data or errors. |
| `alexandria[].alexandriaId` | Unique hex-encoded tracking identifier for the processed request. |
| `alexandria[].capability` | Internal capability name executed by the provider, such as repositories/advisory. |
| `alexandria[].error.code` | Machine-readable error identifier string, such as missing_option. |
| `alexandria[].error.message` | Human-readable description of why the request failed. |
| `alexandria[].error.status` | Numeric HTTP status code associated with the error. |
| `alexandria[].provider` | Service identifier representing the platform provider, such as github-com. |
| `creditsCost` | Number of platform query credits consumed by the request. |

### Notes

- Requests require exactly one identifier parameter: cve_id (e.g., CVE-2021-44228), ghsa_id (e.g., GHSA-jfh8-c2jp-5v3q), or url.
- When a single CVE corresponds to multiple GHSA records, the API returns the reviewed record and lists the alternative identifiers.
- Unrecognized identifiers return a not_found error status.
- To query lists of advisories instead of individual records, use [github/search-advisories](/apis/github/search-advisories) or [github/malware-advisories](/apis/github/malware-advisories).
- Data comes from GitHub and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/advisory.json`](../../../catalog/models/github/advisory.json) · Store page: https://www.sandbase.ai/model/github/advisory
