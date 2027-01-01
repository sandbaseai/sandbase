# Railroad Commission of Texas API: 2 endpoints with pricing and code examples

Call 2 Railroad Commission of Texas endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`rrcsearch3-neubus/filings-file`](../models/rrcsearch3-neubus/filings-file.md) | Downloading a Texas RRC filing's PDF after filings_search: call with offset 0, then with next_offset until complete is true, and join the… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=rrcsearch3-neubus%2Ffilings-file#inspect) |
| [`rrcsearch3-neubus/filings-search`](../models/rrcsearch3-neubus/filings-search.md) | Finding a Texas Railroad Commission filing by company, such as a gas utility's annual report (profile 13) or an operator's P-5… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=rrcsearch3-neubus%2Ffilings-search#inspect) |

## Quick start

[Preview `rrcsearch3-neubus/filings-file` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=rrcsearch3-neubus%2Ffilings-file) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "rrcsearch3-neubus/filings-file", "file_id": "b5c09d75-da79-4366-a5a0-a9e07756b88c", "profile_id": 3}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
