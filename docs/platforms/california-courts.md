# California Courts API: 8 endpoints with pricing and code examples

Call 8 California Courts endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`courts-ca/form`](../models/courts-ca/form.md) | After forms_search or forms_list, or when you already know the form number. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=courts-ca%2Fform#inspect) |
| [`courts-ca/forms-list`](../models/courts-ca/forms-list.md) | To enumerate every court form. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=courts-ca%2Fforms-list#inspect) |
| [`courts-ca/forms-search`](../models/courts-ca/forms-search.md) | To find a court form when you know a topic (`discovery`, `custody`) or a form number prefix. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=courts-ca%2Fforms-search#inspect) |
| [`courts-ca/opinion`](../models/courts-ca/opinion.md) | After opinions_search, to get the DOCX link and confirm the record. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=courts-ca%2Fopinion#inspect) |
| [`courts-ca/opinions-search`](../models/courts-ca/opinions-search.md) | To list recent opinions or to locate one by case number (the case-number filter returns the row with its filing date, which opinion needs). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=courts-ca%2Fopinions-search#inspect) |
| [`courts-ca/rule`](../models/courts-ca/rule.md) | When you know the rule number and need the current text of a California Rule of Court (not a statute: the Code of Civil Procedure lives on… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=courts-ca%2Frule#inspect) |
| [`courts-ca/rules-index`](../models/courts-ca/rules-index.md) | To find rule numbers on a subject before calling rule, or to list a whole title. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=courts-ca%2Frules-index#inspect) |
| [`courts-ca/site-search`](../models/courts-ca/site-search.md) | When you do not know whether the answer is a rule, a form page or a program page. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=courts-ca%2Fsite-search#inspect) |

## Quick start

[Preview `courts-ca/form` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=courts-ca%2Fform) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "courts-ca/form", "form_number": "DISC-001"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
