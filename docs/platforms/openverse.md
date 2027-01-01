# Openverse API: 4 endpoints with pricing and code examples

Call 4 Openverse endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`openverse/get-audio`](../models/openverse/get-audio.md) | Check the licence and attribution of a chosen sound before using it, or get its playable URL and source page. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=openverse%2Fget-audio#inspect) |
| [`openverse/list-sources`](../models/openverse/list-sources.md) | Pick values for search_audio's source filter, or see how much audio each collection contributes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=openverse%2Flist-sources#inspect) |
| [`openverse/related-audio`](../models/openverse/related-audio.md) | Find similar audio tracks using an Openverse track ID or URL. Retrieve related audio items with licensing permissions, metadata, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=openverse%2Frelated-audio#inspect) |
| [`openverse/search-audio`](../models/openverse/search-audio.md) | Find reusable sound effects or music under a licence: "CC0 whoosh sound effects", "rain on window, CC BY or CC0, under 2 minutes",… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=openverse%2Fsearch-audio#inspect) |

## Quick start

[Preview `openverse/get-audio` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=openverse%2Fget-audio) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openverse/get-audio", "id": "eab8a6e2-0ac8-4615-9e0d-ebde30523783"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
