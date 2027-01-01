# Stack Exchange API: 7 endpoints with pricing and code examples

Call 7 Stack Exchange endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`stackexchange/accepted-answers`](../models/stackexchange/accepted-answers.md) | Accepted answers by topic: the top questions on one site carrying every tag in `tagged` (optionally narrowed by `q`), each paired with its… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=stackexchange%2Faccepted-answers#inspect) |
| [`stackexchange/answer`](../models/stackexchange/answer.md) | One answer by `answer_id` or answer `url`, or up to 100 answers by `answer_ids`, on one site. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=stackexchange%2Fanswer#inspect) |
| [`stackexchange/answers`](../models/stackexchange/answers.md) | Answers to one question (by `question_id` + `site` or URL), one page per call, sorted by votes, activity or creation. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=stackexchange%2Fanswers#inspect) |
| [`stackexchange/question`](../models/stackexchange/question.md) | One question identified by `question_id` + `site` or by its URL, with its answers (default: by votes) and the accepted answer surfaced… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=stackexchange%2Fquestion#inspect) |
| [`stackexchange/revisions`](../models/stackexchange/revisions.md) | Edit history of one question or answer by `post_id` or URL, newest first, or one revision by `revision_guid`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=stackexchange%2Frevisions#inspect) |
| [`stackexchange/search`](../models/stackexchange/search.md) | Questions on one Stack Exchange site matching free text (`q`: one term or up to 5 searched together), tags, or title/body text, optionally… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=stackexchange%2Fsearch#inspect) |
| [`stackexchange/sites`](../models/stackexchange/sites.md) | Sites in the Stack Exchange network with the `site` parameter every other function takes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=stackexchange%2Fsites#inspect) |

## Quick start

[Preview `stackexchange/accepted-answers` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=stackexchange%2Faccepted-answers) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stackexchange/accepted-answers", "tagged": ["[]"]}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
