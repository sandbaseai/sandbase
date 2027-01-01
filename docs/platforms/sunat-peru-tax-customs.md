# SUNAT Peru Tax & Customs API: 5 endpoints with pricing and code examples

Call 5 SUNAT Peru Tax & Customs endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sunat-gob-pe/get-daily-exchange-rate`](../models/sunat-gob-pe/get-daily-exchange-rate.md) | Getting today's official Peruvian tax exchange rate (Tipo de Cambio SUNAT) for accounting, invoicing, or customs valuation. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=sunat-gob-pe%2Fget-daily-exchange-rate#inspect) |
| [`sunat-gob-pe/list-monthly-exchange-rates`](../models/sunat-gob-pe/list-monthly-exchange-rates.md) | Retrieving historical monthly SUNAT exchange rate tables for Peruvian tax reconciliation and financial reporting. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=sunat-gob-pe%2Flist-monthly-exchange-rates#inspect) |
| [`sunat-gob-pe/list-notices`](../models/sunat-gob-pe/list-notices.md) | Monitoring SUNAT operational advisories, filing notices, service updates, and tax announcements. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=sunat-gob-pe%2Flist-notices#inspect) |
| [`sunat-gob-pe/list-tax-calendar`](../models/sunat-gob-pe/list-tax-calendar.md) | Checking official monthly Peruvian tax declaration due dates (Cronograma de Obligaciones Mensuales) by RUC digit. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=sunat-gob-pe%2Flist-tax-calendar#inspect) |
| [`sunat-gob-pe/list-uit-values`](../models/sunat-gob-pe/list-uit-values.md) | Looking up Peru's official annual UIT reference amount for tax brackets, fines, and statutory thresholds. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=sunat-gob-pe%2Flist-uit-values#inspect) |

## Quick start

[Preview `sunat-gob-pe/get-daily-exchange-rate` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sunat-gob-pe%2Fget-daily-exchange-rate) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sunat-gob-pe/get-daily-exchange-rate"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
