# ccMixter API: 2 endpoints with pricing and code examples

Call 2 ccMixter endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ccmixter/get-upload`](../models/ccmixter/get-upload.md) | Check the licence and attribution of a chosen track before using it, or list its stems and file links. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ccmixter%2Fget-upload#inspect) |
| [`ccmixter/search-uploads`](../models/ccmixter/search-uploads.md) | Find music beds, loops, stems or vocals that allow your use (pass commercial_use: true to drop every non-commercial licence), then read… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ccmixter%2Fsearch-uploads#inspect) |

## Quick start

[Preview `ccmixter/get-upload` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ccmixter%2Fget-upload) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ccmixter/get-upload", "id": 71622}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
