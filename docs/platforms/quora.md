# Quora API: 6 endpoints with pricing and code examples

Call 6 Quora endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`quora/answers`](../models/quora/answers.md) | Search Quora answers matching specific keywords. Returns answer text, author profiles, question links, and engagement counts. | [$0.002084–$0.02084 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=quora%2Fanswers#inspect) |
| [`quora/posts`](../models/quora/posts.md) | Search Quora posts by keyword and retrieve matching posts with engagement metrics, author metadata, and content snippets. | [$0.002084–$0.02084 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=quora%2Fposts#inspect) |
| [`quora/profiles`](../models/quora/profiles.md) | Search Quora user profiles by keyword to retrieve account details, credentials, and follower counts. | [$0.002084–$0.02084 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=quora%2Fprofiles#inspect) |
| [`quora/questions`](../models/quora/questions.md) | Search for Quora questions matching specific keywords and retrieve engagement metrics like answer counts and follower numbers. It takes a… | [$0.002084–$0.02084 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=quora%2Fquestions#inspect) |
| [`quora/search`](../models/quora/search.md) | Search Quora for questions, answers, posts, profiles, and spaces matching a target keyword. Retrieve engagement metrics, text snippets,… | [$0.002084–$0.02084 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=quora%2Fsearch#inspect) |
| [`quora/topics`](../models/quora/topics.md) | Search for Quora topics by keyword to retrieve topic names, identifiers, URLs, and follower counts. | [$0.002084–$0.02084 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=quora%2Ftopics#inspect) |

## Quick start

[Preview `quora/answers` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=quora%2Fanswers) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "quora/answers", "keyword": "programming"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
