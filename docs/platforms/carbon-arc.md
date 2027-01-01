# Carbon Arc API: 6 endpoints with pricing and code examples

Call 6 Carbon Arc endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`carbon-arc/analysis-text-to-insight`](../models/carbon-arc/analysis-text-to-insight.md) | Answer a natural-language analytical question against Carbon Arc's hosted data panels and internal document archive (1000 credits per… | [variable (reference: $2)](https://sandbaseai.github.io/cli/?model=carbon-arc%2Fanalysis-text-to-insight#inspect) |
| [`carbon-arc/discovery-data-library`](../models/carbon-arc/discovery-data-library.md) | Search and inspect dataset tearsheets, provenance, and supported breakdowns in the Carbon Arc data library (0 credits). | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=carbon-arc%2Fdiscovery-data-library#inspect) |
| [`carbon-arc/discovery-get-insights-from-entity`](../models/carbon-arc/discovery-get-insights-from-entity.md) | List all Carbon Arc insights (metrics/datasets) available for a specific entity (0 credits). | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=carbon-arc%2Fdiscovery-get-insights-from-entity#inspect) |
| [`carbon-arc/events-get-entities-from-event`](../models/carbon-arc/events-get-entities-from-event.md) | Get entities linked to a specific parent event, such as companies for a corporate filing (0 credits). | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=carbon-arc%2Fevents-get-entities-from-event#inspect) |
| [`carbon-arc/events-get-events-from-entity`](../models/carbon-arc/events-get-events-from-entity.md) | Get events linked to a specific entity through shared insights (0 credits). | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=carbon-arc%2Fevents-get-events-from-entity#inspect) |
| [`carbon-arc/events-get-insights-from-event`](../models/carbon-arc/events-get-insights-from-event.md) | Get insights linked to a specific event (0 credits). | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=carbon-arc%2Fevents-get-insights-from-event#inspect) |

## Quick start

[Preview `carbon-arc/analysis-text-to-insight` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=carbon-arc%2Fanalysis-text-to-insight) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "carbon-arc/analysis-text-to-insight", "question": "Show Walmart monthly card spend in 2024"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
