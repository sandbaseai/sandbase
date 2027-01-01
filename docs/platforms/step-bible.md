# STEP Bible API: 3 endpoints with pricing and code examples

Call 3 STEP Bible endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`stepbible/expand-morphology`](../models/stepbible/expand-morphology.md) | Parse a word: turn the grammar code from get_tagged_verse or a lexicon part of speech into words. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=stepbible%2Fexpand-morphology#inspect) |
| [`stepbible/lookup-lexicon`](../models/stepbible/lookup-lexicon.md) | Look up biblical Hebrew and Greek lexicon data by Strong's number. Get definitions, original lemmas, transliterations, and parts of speech. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=stepbible%2Flookup-lexicon#inspect) |
| [`stepbible/search-lexicon`](../models/stepbible/search-lexicon.md) | Find the Strong's number of a Hebrew or Greek word, or which original words translate an English word, before lookup_lexicon or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=stepbible%2Fsearch-lexicon#inspect) |

## Quick start

[Preview `stepbible/expand-morphology` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=stepbible%2Fexpand-morphology) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stepbible/expand-morphology", "code": "V-AAI-3S"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
