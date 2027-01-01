# Ubuntu API: 4 endpoints with pricing and code examples

Call 4 Ubuntu endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ubuntu/cve`](../models/ubuntu/cve.md) | You need to know whether a CVE is fixed in Ubuntu, in which release and package version, or why it is still open. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ubuntu%2Fcve#inspect) |
| [`ubuntu/cves`](../models/ubuntu/cves.md) | Search Ubuntu security vulnerabilities, CVSS scores, and fixing USNs by package, release, priority, or status to evaluate patch… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ubuntu%2Fcves#inspect) |
| [`ubuntu/notice`](../models/ubuntu/notice.md) | You have a USN or LSN id (or its URL) and need which packages and versions fix it on which Ubuntu releases. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ubuntu%2Fnotice#inspect) |
| [`ubuntu/notices`](../models/ubuntu/notices.md) | Search Ubuntu Security and Livepatch notices by CVE, package, release, or date. Retrieve affected releases, patched package versions, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ubuntu%2Fnotices#inspect) |

## Quick start

[Preview `ubuntu/cve` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ubuntu%2Fcve) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ubuntu/cve", "cve_id": "CVE-2021-44228"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
