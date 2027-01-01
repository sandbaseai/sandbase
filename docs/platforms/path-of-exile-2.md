# Path of Exile 2 API: 4 endpoints with pricing and code examples

Call 4 Path of Exile 2 endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`pathofexile2/get-patch-notes`](../models/pathofexile2/get-patch-notes.md) | Use with a thread_id from list_patch_notes or list_announcements to read the full patch notes text and bullet points. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=pathofexile2%2Fget-patch-notes#inspect) |
| [`pathofexile2/list-announcements`](../models/pathofexile2/list-announcements.md) | Use to read official Path of Exile 2 developer updates, league reveals, and news announcements. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=pathofexile2%2Flist-announcements#inspect) |
| [`pathofexile2/list-leagues`](../models/pathofexile2/list-leagues.md) | Use to get the currently active Path of Exile 2 challenge, hardcore, and standard leagues and official hub content sections. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=pathofexile2%2Flist-leagues#inspect) |
| [`pathofexile2/list-patch-notes`](../models/pathofexile2/list-patch-notes.md) | Use to discover recent Path of Exile 2 patches, hotfixes, and restarts and obtain thread_id values for get_patch_notes. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=pathofexile2%2Flist-patch-notes#inspect) |

## Quick start

[Preview `pathofexile2/get-patch-notes` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=pathofexile2%2Fget-patch-notes) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pathofexile2/get-patch-notes", "thread_id": "4016665"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
