# Banco Central do Brasil API: 13 endpoints with pricing and code examples

Call 13 Banco Central do Brasil endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bcb-gov-br/credit-modalities`](../models/bcb-gov-br/credit-modalities.md) | Discover which credit modalities exist for individuals or companies and which function (daily or monthly) serves them, before querying… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bcb-gov-br%2Fcredit-modalities#inspect) |
| [`bcb-gov-br/credit-periods`](../models/bcb-gov-br/credit-periods.md) | List five-business-day credit rate observation periods from Banco Central do Brasil. Filter records by date prefix and paginate using skip… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bcb-gov-br%2Fcredit-periods#inspect) |
| [`bcb-gov-br/credit-rates`](../models/bcb-gov-br/credit-rates.md) | Compare mortgage (financiamento imobiliário) lending rates by bank for a month. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bcb-gov-br%2Fcredit-rates#inspect) |
| [`bcb-gov-br/credit-rates-daily`](../models/bcb-gov-br/credit-rates-daily.md) | Get institution-level daily credit interest rate rankings from Banco Central do Brasil by period start date, borrowing segment, and credit… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bcb-gov-br%2Fcredit-rates-daily#inspect) |
| [`bcb-gov-br/datasets-search`](../models/bcb-gov-br/datasets-search.md) | Find an SGS series code or an Olinda service name before calling `sgs_series` or `olinda_service`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bcb-gov-br%2Fdatasets-search#inspect) |
| [`bcb-gov-br/focus-expectations`](../models/bcb-gov-br/focus-expectations.md) | Market consensus for inflation, policy rate, GDP or FX by reference month/year or Copom meeting. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bcb-gov-br%2Ffocus-expectations#inspect) |
| [`bcb-gov-br/olinda-service`](../models/bcb-gov-br/olinda-service.md) | See which entity sets and functions an Olinda service exposes before querying it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bcb-gov-br%2Folinda-service#inspect) |
| [`bcb-gov-br/payment-statistics`](../models/bcb-gov-br/payment-statistics.md) | SPI settlement volumes, payment-instrument mix, cash in circulation. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bcb-gov-br%2Fpayment-statistics#inspect) |
| [`bcb-gov-br/pix-statistics`](../models/bcb-gov-br/pix-statistics.md) | PIX volumes by municipality or segment, registered keys, DICT users. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bcb-gov-br%2Fpix-statistics#inspect) |
| [`bcb-gov-br/ptax-currencies`](../models/bcb-gov-br/ptax-currencies.md) | Discover which currency symbols `ptax_currency` accepts. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bcb-gov-br%2Fptax-currencies#inspect) |
| [`bcb-gov-br/ptax-currency`](../models/bcb-gov-br/ptax-currency.md) | Rates for EUR, GBP, JPY, ... | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bcb-gov-br%2Fptax-currency#inspect) |
| [`bcb-gov-br/ptax-usd`](../models/bcb-gov-br/ptax-usd.md) | USD/BRL PTAX for a day or a range. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bcb-gov-br%2Fptax-usd#inspect) |
| [`bcb-gov-br/sgs-series`](../models/bcb-gov-br/sgs-series.md) | Get the numbers for a known SGS code. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bcb-gov-br%2Fsgs-series#inspect) |

## Quick start

[Preview `bcb-gov-br/credit-modalities` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bcb-gov-br%2Fcredit-modalities) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bcb-gov-br/credit-modalities"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
