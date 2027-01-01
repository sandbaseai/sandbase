# NIST NVD API: 3 endpoints with pricing and code examples

Call 3 NIST NVD endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nvd/cve`](../models/nvd/cve.md) | You have a CVE id (CVE-2021-44228) or an nvd.nist.gov/vuln/detail URL and need its severity, weakness, affected products, exploitation… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nvd%2Fcve#inspect) |
| [`nvd/recent`](../models/nvd/recent.md) | Track recent NVD CVE records filtered by rolling day window, CVSS v3 severity, and CISA KEV status. Get CVSS metrics, CWE tags, and CPE… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nvd%2Frecent#inspect) |
| [`nvd/search`](../models/nvd/search.md) | Find CVEs affecting a product or version (cpe_match cpe:2.3:a:apache:log4j:2.14.1), with a weakness (CWE-79), that are actively exploited… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nvd%2Fsearch#inspect) |

## Quick start

[Preview `nvd/cve` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nvd%2Fcve) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nvd/cve", "cve_id": "CVE-2025-0282"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
