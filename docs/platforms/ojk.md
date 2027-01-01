# OJK API: 3 endpoints with pricing and code examples

Call 3 OJK endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ojk-go-id/get-release`](../models/ojk-go-id/get-release.md) | Retrieving the complete text and downloadable PDF attachments of a specific OJK press release or publication. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ojk-go-id%2Fget-release#inspect) |
| [`ojk-go-id/list-press-releases`](../models/ojk-go-id/list-press-releases.md) | Monitoring Indonesian financial regulation, POJK announcements, banking stability updates, and enforcement actions. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ojk-go-id%2Flist-press-releases#inspect) |
| [`ojk-go-id/list-publications`](../models/ojk-go-id/list-publications.md) | Finding OJK banking snapshots, Islamic finance reports, and regulatory roadmaps. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ojk-go-id%2Flist-publications#inspect) |

## Quick start

[Preview `ojk-go-id/get-release` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ojk-go-id%2Fget-release) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ojk-go-id/get-release", "url": "https://www.ojk.go.id/en/berita-dan-kegiatan/siaran-pers/Pages/OJK-Sanctions-Three-Securities-Companies-and-Eight-Parties-Related-to-DSSA-Transactions.aspx"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
