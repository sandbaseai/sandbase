# CISA API: 10 endpoints with pricing and code examples

Call 10 CISA endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`cisa-kev/aa-advisory`](../models/cisa-kev/aa-advisory.md) | You have an AA- alert code or a cisa.gov advisory or alert URL and need what CISA says: who is behind it, which CVEs and techniques, what… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cisa-kev%2Faa-advisory#inspect) |
| [`cisa-kev/aa-indicators`](../models/cisa-kev/aa-indicators.md) | You need the IOCs (IPs, hashes, domains) or the malware and techniques of a CISA advisory for detection or enrichment. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cisa-kev%2Faa-indicators#inspect) |
| [`cisa-kev/aa-latest`](../models/cisa-kev/aa-latest.md) | What did CISA post this week or this month: the latest joint advisories or alerts, with their CVEs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cisa-kev%2Faa-latest#inspect) |
| [`cisa-kev/aa-search`](../models/cisa-kev/aa-search.md) | You need the CISA advisories about an actor, malware, CVE, sector or period, or want to turn a filtered cisa.gov listing URL into data. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cisa-kev%2Faa-search#inspect) |
| [`cisa-kev/ics-advisory`](../models/cisa-kev/ics-advisory.md) | You have an ICSA-/ICSMA- id (ICSA-24-284-20) or a cisa.gov/news-events/ics-advisories or ics-medical-advisories URL and need affected OT… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cisa-kev%2Fics-advisory#inspect) |
| [`cisa-kev/ics-latest`](../models/cisa-kev/ics-latest.md) | What did CISA post or change for industrial control systems or medical devices this week? | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cisa-kev%2Fics-latest#inspect) |
| [`cisa-kev/ics-search`](../models/cisa-kev/ics-search.md) | Find CISA's advisories for an OT or medical vendor or product (Rockwell ControlLogix, Siemens SIMATIC, Baxter), for a CVE, for a sector,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cisa-kev%2Fics-search#inspect) |
| [`cisa-kev/kev-lookup`](../models/cisa-kev/kev-lookup.md) | You have CVE ids and need to know whether they are known exploited, whether ransomware uses them, and what CISA requires and by when. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cisa-kev%2Fkev-lookup#inspect) |
| [`cisa-kev/kev-recent`](../models/cisa-kev/kev-recent.md) | You need what CISA added to KEV today, this week or this month, or to answer a 'CISA adds N known exploited vulnerabilities' alert. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cisa-kev%2Fkev-recent#inspect) |
| [`cisa-kev/kev-search`](../models/cisa-kev/kev-search.md) | You want every known exploited vulnerability for a vendor or product, those used by ransomware, those added or due in a date range, or the… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cisa-kev%2Fkev-search#inspect) |

## Quick start

[Preview `cisa-kev/aa-advisory` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=cisa-kev%2Faa-advisory) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cisa-kev/aa-advisory", "advisory_id": "AA26-293A"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
