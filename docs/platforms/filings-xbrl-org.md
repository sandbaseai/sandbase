# filings.xbrl.org API: 1 endpoints with pricing and code examples

Call 1 filings.xbrl.org endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`filings-xbrl/filings`](../models/filings-xbrl/filings.md) | Use with an LEI (gleif-org resolves one from a name, a KvK number or a codice fiscale) to find a listed company's ESEF annual reports, or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=filings-xbrl%2Ffilings#inspect) |

## Quick start

[Preview `filings-xbrl/filings` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=filings-xbrl%2Ffilings) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "filings-xbrl/filings"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
