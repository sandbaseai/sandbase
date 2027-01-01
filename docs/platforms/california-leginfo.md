# California LegInfo API: 8 endpoints with pricing and code examples

Call 8 California LegInfo endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`leginfo-legislature-ca/bill`](../models/leginfo-legislature-ca/bill.md) | You have a bill_id (from bill_search or the site) and need what the bill says. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=leginfo-legislature-ca%2Fbill#inspect) |
| [`leginfo-legislature-ca/bill-history`](../models/leginfo-legislature-ca/bill-history.md) | You have a bill_id and need the full procedural history rather than the last five actions bill_status returns. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=leginfo-legislature-ca%2Fbill-history#inspect) |
| [`leginfo-legislature-ca/bill-search`](../models/leginfo-legislature-ca/bill-search.md) | You need bills about a topic in a given session; take bill_id from a result into bill, bill_status, bill_history or bill_votes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=leginfo-legislature-ca%2Fbill-search#inspect) |
| [`leginfo-legislature-ca/bill-status`](../models/leginfo-legislature-ca/bill-status.md) | You have a bill_id and need where the bill is now, who carries it, and how it is classified. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=leginfo-legislature-ca%2Fbill-status#inspect) |
| [`leginfo-legislature-ca/bill-votes`](../models/leginfo-legislature-ca/bill-votes.md) | You have a bill_id and need who voted how. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=leginfo-legislature-ca%2Fbill-votes#inspect) |
| [`leginfo-legislature-ca/code-article`](../models/leginfo-legislature-ca/code-article.md) | You have a hierarchy node from code_toc (or the hierarchy of a code_section) and need all sections under it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=leginfo-legislature-ca%2Fcode-article#inspect) |
| [`leginfo-legislature-ca/code-section`](../models/leginfo-legislature-ca/code-section.md) | Get the text, legal hierarchy, enactment notes, and source URL for a California statute by providing a law code abbreviation and section… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=leginfo-legislature-ca%2Fcode-section#inspect) |
| [`leginfo-legislature-ca/code-toc`](../models/leginfo-legislature-ca/code-toc.md) | You need to browse or enumerate a code, or find the article that holds a section range before calling code_article. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=leginfo-legislature-ca%2Fcode-toc#inspect) |

## Quick start

[Preview `leginfo-legislature-ca/bill` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=leginfo-legislature-ca%2Fbill) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "leginfo-legislature-ca/bill", "bill_id": "202520260AB2793"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
