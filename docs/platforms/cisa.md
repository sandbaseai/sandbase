# CISA API: 10 endpoints with pricing and code examples

Call 10 CISA endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`cisa-kev/aa-advisory`](../models/cisa-kev/aa-advisory.md) | You have an AA- alert code or a cisa.gov advisory or alert URL and need what CISA says: who is behind it, which CVEs and techniques, what… | about $0.01 per call |
| [`cisa-kev/aa-indicators`](../models/cisa-kev/aa-indicators.md) | You need the IOCs (IPs, hashes, domains) or the malware and techniques of a CISA advisory for detection or enrichment. | about $0.01 per call |
| [`cisa-kev/aa-latest`](../models/cisa-kev/aa-latest.md) | What did CISA post this week or this month: the latest joint advisories or alerts, with their CVEs. | about $0.01 per call |
| [`cisa-kev/aa-search`](../models/cisa-kev/aa-search.md) | You need the CISA advisories about an actor, malware, CVE, sector or period, or want to turn a filtered cisa.gov listing URL into data. | about $0.01 per call |
| [`cisa-kev/ics-advisory`](../models/cisa-kev/ics-advisory.md) | You have an ICSA-/ICSMA- id (ICSA-24-284-20) or a cisa.gov/news-events/ics-advisories or ics-medical-advisories URL and need affected OT… | about $0.01 per call |
| [`cisa-kev/ics-latest`](../models/cisa-kev/ics-latest.md) | What did CISA post or change for industrial control systems or medical devices this week? | about $0.01 per call |
| [`cisa-kev/ics-search`](../models/cisa-kev/ics-search.md) | Find CISA's advisories for an OT or medical vendor or product (Rockwell ControlLogix, Siemens SIMATIC, Baxter), for a CVE, for a sector,… | about $0.01 per call |
| [`cisa-kev/kev-lookup`](../models/cisa-kev/kev-lookup.md) | You have CVE ids and need to know whether they are known exploited, whether ransomware uses them, and what CISA requires and by when. | about $0.01 per call |
| [`cisa-kev/kev-recent`](../models/cisa-kev/kev-recent.md) | You need what CISA added to KEV today, this week or this month, or to answer a 'CISA adds N known exploited vulnerabilities' alert. | about $0.01 per call |
| [`cisa-kev/kev-search`](../models/cisa-kev/kev-search.md) | You want every known exploited vulnerability for a vendor or product, those used by ransomware, those added or due in a date range, or the… | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cisa-kev/aa-advisory"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
