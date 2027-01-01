# Open Science Framework API: 4 endpoints with pricing and code examples

Call 4 Open Science Framework endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`osf/get-node`](../models/osf/get-node.md) | When you have an OSF node ID or URL and want its title, description, category, tags, timestamps, and canonical URL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=osf%2Fget-node#inspect) |
| [`osf/list-node-files`](../models/osf/list-node-files.md) | When inspecting datasets, PDFs, code, or supplementary materials attached to an OSF project. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=osf%2Flist-node-files#inspect) |
| [`osf/search-nodes`](../models/osf/search-nodes.md) | When searching OSF for public research projects, datasets, replication studies, or lab workspaces. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=osf%2Fsearch-nodes#inspect) |
| [`osf/search-preprints`](../models/osf/search-preprints.md) | When discovering recent open-access preprints on OSF Preprints, PsyArXiv, SocArXiv, or other OSF-hosted preprint servers. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=osf%2Fsearch-preprints#inspect) |

## Quick start

[Preview `osf/get-node` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=osf%2Fget-node) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "osf/get-node", "node_id": "ezum7"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
