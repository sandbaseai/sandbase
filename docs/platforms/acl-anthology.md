# ACL Anthology API: 4 endpoints with pricing and code examples

Call 4 ACL Anthology endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`aclanthology/get-paper`](../models/aclanthology/get-paper.md) | Get publication metadata, direct PDF download links, and BibTeX citations for a specific paper using its ACL Anthology identifier or URL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=aclanthology%2Fget-paper#inspect) |
| [`aclanthology/list-venue-volumes`](../models/aclanthology/list-venue-volumes.md) | Finding volume IDs (such as 2024.acl-long, 2024.acl-short) for a given conference or journal. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=aclanthology%2Flist-venue-volumes#inspect) |
| [`aclanthology/list-venues`](../models/aclanthology/list-venues.md) | Discovering ACL Anthology venue slugs (such as acl, emnlp, naacl, cl, tacl) for list_venue_volumes. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=aclanthology%2Flist-venues#inspect) |
| [`aclanthology/list-volume-papers`](../models/aclanthology/list-volume-papers.md) | Browsing or filtering papers inside a specific conference proceedings volume without downloading the full archive. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=aclanthology%2Flist-volume-papers#inspect) |

## Quick start

[Preview `aclanthology/get-paper` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=aclanthology%2Fget-paper) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "aclanthology/get-paper", "paper_id": "2024.acl-long.1"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
