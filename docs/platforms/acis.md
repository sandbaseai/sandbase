# ACIS API: 1 endpoints with pricing and code examples

Call 1 ACIS endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`rcc-acis/station-daily-history`](../models/rcc-acis/station-daily-history.md) | Actual gauge readings near a field rather than the gridded estimate; a rain total from the nearest CoCoRaHS or airport station. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rcc-acis%2Fstation-daily-history#inspect) |

## Quick start

[Preview `rcc-acis/station-daily-history` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=rcc-acis%2Fstation-daily-history) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "rcc-acis/station-daily-history", "uid": 29871}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
