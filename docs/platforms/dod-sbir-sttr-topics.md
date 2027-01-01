# DoD SBIR/STTR topics API: 7 endpoints with pricing and code examples

Call 7 DoD SBIR/STTR topics endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`dodsbirsttr-mil/get-release-schedule`](../models/dodsbirsttr-mil/get-release-schedule.md) | Answer when the next topics will be released or close, independent of a specific solicitation. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dodsbirsttr-mil%2Fget-release-schedule#inspect) |
| [`dodsbirsttr-mil/get-solicitation-releases`](../models/dodsbirsttr-mil/get-solicitation-releases.md) | Get the deadline calendar and instruction documents of a BAA after list_solicitations. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dodsbirsttr-mil%2Fget-solicitation-releases#inspect) |
| [`dodsbirsttr-mil/get-topic`](../models/dodsbirsttr-mil/get-topic.md) | Read a topic's requirements after a search, or jump straight to a known topic number such as N241-032. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dodsbirsttr-mil%2Fget-topic#inspect) |
| [`dodsbirsttr-mil/get-topic-questions`](../models/dodsbirsttr-mil/get-topic-questions.md) | See clarifications the government published for a topic; an empty list is a legitimate answer for topics without published Q&A. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dodsbirsttr-mil%2Fget-topic-questions#inspect) |
| [`dodsbirsttr-mil/list-filter-values`](../models/dodsbirsttr-mil/list-filter-values.md) | Resolve human filter labels to the ids search_topics expects. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dodsbirsttr-mil%2Flist-filter-values#inspect) |
| [`dodsbirsttr-mil/list-solicitations`](../models/dodsbirsttr-mil/list-solicitations.md) | Discover cycle_names for search_topics or solicitation_cycle_ids for get_solicitation_releases. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dodsbirsttr-mil%2Flist-solicitations#inspect) |
| [`dodsbirsttr-mil/search-topics`](../models/dodsbirsttr-mil/search-topics.md) | Find topics and their deadlines; take topic_id into get_topic or get_topic_questions. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dodsbirsttr-mil%2Fsearch-topics#inspect) |

## Quick start

[Preview `dodsbirsttr-mil/get-release-schedule` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=dodsbirsttr-mil%2Fget-release-schedule) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dodsbirsttr-mil/get-release-schedule"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
