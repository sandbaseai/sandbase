# Aptoide API: 3 endpoints with pricing and code examples

Call 3 Aptoide endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`aptoide/app`](../models/aptoide/app.md) | Metadata for one Android package on Aptoide: latest APK (version name/code, size, md5, min SDK, signing certificate, malware scan),… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aptoide%2Fapp#inspect) |
| [`aptoide/search`](../models/aptoide/search.md) | Search Aptoide's Android APK catalog by keyword (app name, developer or package fragment). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aptoide%2Fsearch#inspect) |
| [`aptoide/versions`](../models/aptoide/versions.md) | Version history for one Android package: the APK uploads Aptoide holds across its stores, newest first, each with version name/code, size,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aptoide%2Fversions#inspect) |

## Quick start

[Preview `aptoide/app` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=aptoide%2Fapp) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "aptoide/app", "package": "com.whatsapp"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
