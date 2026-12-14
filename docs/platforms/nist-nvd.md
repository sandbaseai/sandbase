# NIST NVD API: 3 endpoints with pricing and code examples

Call 3 NIST NVD endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`nvd/cve`](../models/nvd/cve.md) | You have a CVE id (CVE-2021-44228) or an nvd.nist.gov/vuln/detail URL and need its severity, weakness, affected products, exploitation… | about $0.01 per call |
| [`nvd/recent`](../models/nvd/recent.md) | Monitoring: what NVD published or changed recently, e.g. | about $0.01 per call |
| [`nvd/search`](../models/nvd/search.md) | Find CVEs affecting a product or version (cpe_match cpe:2.3:a:apache:log4j:2.14.1), with a weakness (CWE-79), that are actively exploited… | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nvd/cve"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
