# Instatus API: 4 endpoints with pricing and code examples

Call 4 Instatus endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`instatus/get-help-doc`](../models/instatus/get-help-doc.md) | Reading a specific Instatus Help or API documentation page by path or URL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=instatus%2Fget-help-doc#inspect) |
| [`instatus/get-service-status`](../models/instatus/get-service-status.md) | Get operational status, outage report counts, and active incidents for third-party services using a service slug or Instatus Now URL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=instatus%2Fget-service-status#inspect) |
| [`instatus/list-help-docs`](../models/instatus/list-help-docs.md) | Discovering Instatus documentation articles on status pages, API endpoints, monitors, webhooks, and integrations. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=instatus%2Flist-help-docs#inspect) |
| [`instatus/list-outages`](../models/instatus/list-outages.md) | Discovering active internet outages, degraded services, or spiking outage reports right now. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=instatus%2Flist-outages#inspect) |

## Quick start

[Preview `instatus/get-help-doc` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=instatus%2Fget-help-doc) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "instatus/get-help-doc", "path": "/help/api/audience-groups"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
