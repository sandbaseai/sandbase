# EUR-Lex API: 7 endpoints with pricing and code examples

Call 7 EUR-Lex endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`eur-lex/law-act`](../models/eur-lex/law-act.md) | Metadata record for one EU legal act identified by CELEX number or by type/year/number (e.g. | about $0.01 per call |
| [`eur-lex/law-act-text`](../models/eur-lex/law-act-text.md) | Full text of one EU legal act (by CELEX or type/year/number) in a chosen official language, taken from the Publications Office (Cellar)… | about $0.01 per call |
| [`eur-lex/law-official-journal`](../models/eur-lex/law-official-journal.md) | Acts published in the Official Journal of the EU on one date (the EUR-Lex OJ daily view), from Cellar: CELEX, series (L or C), act-by-act… | about $0.01 per call |
| [`eur-lex/law-search`](../models/eur-lex/law-search.md) | Find EU documents whose English title contains every word of `query` (Cellar full-text index over titles, not body text), optionally… | about $0.01 per call |
| [`eur-lex/law-transposition`](../models/eur-lex/law-transposition.md) | National transposition measures (NIM) that Member States notified for one EU directive (by CELEX or type/year/number): per-country totals… | about $0.01 per call |
| [`eur-lex/tenders-tender`](../models/eur-lex/tenders-tender.md) | One TED procurement notice by publication number (e.g. | about $0.01 per call |
| [`eur-lex/tenders-tenders`](../models/eur-lex/tenders-tenders.md) | Search EU public procurement notices on TED (Tenders Electronic Daily) by full-text words, buyer country, CPV code, publication date range… | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eur-lex/law-act"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
