# Poland Tax Portal API: 4 endpoints with pricing and code examples

Call 4 Poland Tax Portal endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`podatki-gov-pl/get-article`](../models/podatki-gov-pl/get-article.md) | Reading the full Polish Ministry of Finance announcement or tax guidance document. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=podatki-gov-pl%2Fget-article#inspect) |
| [`podatki-gov-pl/list-news`](../models/podatki-gov-pl/list-news.md) | List official Polish tax portal announcements and legal changes. Search notices by keyword query with limit, page, and continuation cursor… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=podatki-gov-pl%2Flist-news#inspect) |
| [`podatki-gov-pl/lookup-vat-taxpayer`](../models/podatki-gov-pl/lookup-vat-taxpayer.md) | Verifying a Polish company's active VAT status, KRS/REGON numbers, registered address, and whitelisted bank accounts. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=podatki-gov-pl%2Flookup-vat-taxpayer#inspect) |
| [`podatki-gov-pl/verify-vat-bank-account`](../models/podatki-gov-pl/verify-vat-bank-account.md) | Compliance verification before paying a Polish VAT invoice (split-payment / White List check). | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=podatki-gov-pl%2Fverify-vat-bank-account#inspect) |

## Quick start

[Preview `podatki-gov-pl/get-article` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=podatki-gov-pl%2Fget-article) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "podatki-gov-pl/get-article", "url": "https://www.podatki.gov.pl/aktualnosci/wygaszanie-starych-adresow-wykazu-podatnikow-vat-111226"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
