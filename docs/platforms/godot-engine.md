# Godot Engine API: 5 endpoints with pricing and code examples

Call 5 Godot Engine endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`godotengine/get-asset`](../models/godotengine/get-asset.md) | To inspect a specific Godot Asset Library addon or tool by ID. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=godotengine%2Fget-asset#inspect) |
| [`godotengine/get-class-doc`](../models/godotengine/get-class-doc.md) | To read API reference documentation for a Godot class such as Node, Node2D, CharacterBody2D, or RigidBody3D. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=godotengine%2Fget-class-doc#inspect) |
| [`godotengine/list-news`](../models/godotengine/list-news.md) | To read the latest Godot Engine official news and announcements. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=godotengine%2Flist-news#inspect) |
| [`godotengine/list-releases`](../models/godotengine/list-releases.md) | To check latest stable, RC, beta, or historical Godot Engine release versions. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=godotengine%2Flist-releases#inspect) |
| [`godotengine/search-assets`](../models/godotengine/search-assets.md) | To find community and official Godot plugins, shaders, scripts, and tools. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=godotengine%2Fsearch-assets#inspect) |

## Quick start

[Preview `godotengine/get-asset` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=godotengine%2Fget-asset) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "godotengine/get-asset", "asset_id": "431"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
