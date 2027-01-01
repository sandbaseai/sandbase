# Vulnerabilities API: 11 endpoints with pricing and code examples

Call 11 Vulnerabilities endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`vulnerabilities/advisory-detail`](../models/vulnerabilities/advisory-detail.md) | Get detailed security advisory records from the OSV database using an advisory identifier or link. | [$0.001146 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vulnerabilities%2Fadvisory-detail#inspect) |
| [`vulnerabilities/cve-detail`](../models/vulnerabilities/cve-detail.md) | Look up detailed records for a specific CVE identifier, including CVSS ratings, EPSS probabilities, CISA KEV status, and affected product… | [$0.001667 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vulnerabilities%2Fcve-detail#inspect) |
| [`vulnerabilities/cve-history`](../models/vulnerabilities/cve-history.md) | List chronological modifications recorded for a specific CVE identifier. Each response provides timestamps, event descriptions, reporters,… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vulnerabilities%2Fcve-history#inspect) |
| [`vulnerabilities/cve-triage`](../models/vulnerabilities/cve-triage.md) | Look up remediation priorities for up to 20 CVE IDs using CVSS scores, EPSS probabilities, and CISA KEV listings. | [$0.001791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vulnerabilities%2Fcve-triage#inspect) |
| [`vulnerabilities/epss-history`](../models/vulnerabilities/epss-history.md) | Get daily Exploit Prediction Scoring System (EPSS) scores and percentiles for a specified CVE across the past 31 days. | [$0.039042 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vulnerabilities%2Fepss-history#inspect) |
| [`vulnerabilities/epss-scores`](../models/vulnerabilities/epss-scores.md) | Look up Exploit Prediction Scoring System (EPSS) scores and percentiles for an array of up to 50 CVE identifiers. | [$0.001249 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vulnerabilities%2Fepss-scores#inspect) |
| [`vulnerabilities/epss-top`](../models/vulnerabilities/epss-top.md) | List Common Vulnerabilities and Exposures (CVEs) with the highest Exploit Prediction Scoring System (EPSS) scores for a given calendar… | [$0.025188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vulnerabilities%2Fepss-top#inspect) |
| [`vulnerabilities/kev-vendors`](../models/vulnerabilities/kev-vendors.md) | List known exploited vulnerability counts grouped by vendor, with options to filter by vendor name and sort by risk metrics. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vulnerabilities%2Fkev-vendors#inspect) |
| [`vulnerabilities/kev-weaknesses`](../models/vulnerabilities/kev-weaknesses.md) | List Common Weakness Enumeration (CWE) categories ranked by the number of known exploited vulnerabilities linked to them. Filter by… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vulnerabilities%2Fkev-weaknesses#inspect) |
| [`vulnerabilities/packages-batch`](../models/vulnerabilities/packages-batch.md) | Look up known advisory counts and security advisory identifiers for up to 20 software packages by ecosystem, name, and version. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vulnerabilities%2Fpackages-batch#inspect) |
| [`vulnerabilities/product-search`](../models/vulnerabilities/product-search.md) | Search the NVD Common Platform Enumeration dictionary for software and hardware records matching a vendor or product name. Returns… | [$0.038395 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vulnerabilities%2Fproduct-search#inspect) |

## Quick start

[Preview `vulnerabilities/advisory-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=vulnerabilities%2Fadvisory-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vulnerabilities/advisory-detail", "advisory_id": "GHSA-jf85-cpcp-j695"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
