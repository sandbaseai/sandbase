# OpenCVE API: 3 endpoints with pricing and code examples

Call 3 OpenCVE endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`opencve/get-cve`](../models/opencve/get-cve.md) | Look up vulnerability records by CVE ID. Get CVSS severity ratings, EPSS exploit prediction scores, CWE classifications, and security… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=opencve%2Fget-cve#inspect) |
| [`opencve/search-cves`](../models/opencve/search-cves.md) | Searching recent or historical CVEs with CVSS, EPSS, KEV, and affected vendor/product tags. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=opencve%2Fsearch-cves#inspect) |
| [`opencve/search-vendors`](../models/opencve/search-vendors.md) | Finding OpenCVE vendor slugs to filter vulnerabilities by vendor. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=opencve%2Fsearch-vendors#inspect) |

## Quick start

[Preview `opencve/get-cve` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=opencve%2Fget-cve) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "opencve/get-cve", "cve_id": "CVE-2024-3094"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
