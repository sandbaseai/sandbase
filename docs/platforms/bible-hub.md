# Bible Hub API: 4 endpoints with pricing and code examples

Call 4 Bible Hub endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`biblehub/get-parallel-verse`](../models/biblehub/get-parallel-verse.md) | Compare wordings of a verse across translations, quote a verse in a specific public-domain translation, or show how older English Bibles… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=biblehub%2Fget-parallel-verse#inspect) |
| [`biblehub/get-strongs-entry`](../models/biblehub/get-strongs-entry.md) | Look up the original word behind a verse, a word study such as agape (G25) or ra'ah (H7462), or the meaning of a Strong's number cited in… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=biblehub%2Fget-strongs-entry#inspect) |
| [`biblehub/get-verse-commentaries`](../models/biblehub/get-verse-commentaries.md) | Compare how many classic commentators explain one verse in a single call, for a sermon, Bible study, devotional or to check an… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=biblehub%2Fget-verse-commentaries#inspect) |
| [`biblehub/list-commentaries`](../models/biblehub/list-commentaries.md) | Discover the commentary ids for get_commentary, see who covers a chapter (Spurgeon's Treasury of David covers Psalms only, Keil-Delitzsch… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=biblehub%2Flist-commentaries#inspect) |

## Quick start

[Preview `biblehub/get-parallel-verse` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=biblehub%2Fget-parallel-verse) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "biblehub/get-parallel-verse", "reference": "John 3:16"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
