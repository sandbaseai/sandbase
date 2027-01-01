# EUR-Lex API: 7 endpoints with pricing and code examples

Call 7 EUR-Lex endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`eur-lex/law-act`](../models/eur-lex/law-act.md) | Look up EU legal act metadata, validity status, ELI identifiers, and dates by CELEX ID, document type, year, and number, or direct EUR-Lex… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=eur-lex%2Flaw-act#inspect) |
| [`eur-lex/law-act-text`](../models/eur-lex/law-act-text.md) | Full text of one EU legal act (by CELEX or type/year/number) in a chosen official language, taken from the Publications Office (Cellar)… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=eur-lex%2Flaw-act-text#inspect) |
| [`eur-lex/law-official-journal`](../models/eur-lex/law-official-journal.md) | Acts published in the Official Journal of the EU on one date (the EUR-Lex OJ daily view), from Cellar: CELEX, series (L or C), act-by-act… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=eur-lex%2Flaw-official-journal#inspect) |
| [`eur-lex/law-search`](../models/eur-lex/law-search.md) | Find EU documents whose English title contains every word of `query` (Cellar full-text index over titles, not body text), optionally… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=eur-lex%2Flaw-search#inspect) |
| [`eur-lex/law-transposition`](../models/eur-lex/law-transposition.md) | National transposition measures (NIM) that Member States notified for one EU directive (by CELEX or type/year/number): per-country totals… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=eur-lex%2Flaw-transposition#inspect) |
| [`eur-lex/tenders-tender`](../models/eur-lex/tenders-tender.md) | Get TED public procurement notice metadata by publication number, including buyer details, submission deadlines, contract values, and CPV… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=eur-lex%2Ftenders-tender#inspect) |
| [`eur-lex/tenders-tenders`](../models/eur-lex/tenders-tenders.md) | Search EU public procurement notices on TED (Tenders Electronic Daily) by full-text words, buyer country, CPV code, publication date range… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=eur-lex%2Ftenders-tenders#inspect) |

## Quick start

[Preview `eur-lex/law-act` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=eur-lex%2Flaw-act) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eur-lex/law-act", "celex": "32016R0679"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
