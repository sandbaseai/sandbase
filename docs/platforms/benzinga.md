# Benzinga API: 11 endpoints with pricing and code examples

Call 11 Benzinga endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`benzinga/calendar-consensus-ratings`](../models/benzinga/calendar-consensus-ratings.md) | Use for where analysts stand in aggregate right now on one company. | [variable (reference: $0.06)](https://sandbaseai.github.io/cli/?model=benzinga%2Fcalendar-consensus-ratings#inspect) |
| [`benzinga/calendar-mergers-acquisitions`](../models/benzinga/calendar-mergers-acquisitions.md) | Use for who is buying whom, at what price, and whether the deal is pending or closed. | [variable (reference: $0.03)](https://sandbaseai.github.io/cli/?model=benzinga%2Fcalendar-mergers-acquisitions#inspect) |
| [`benzinga/calendar-ratings`](../models/benzinga/calendar-ratings.md) | Use for how analysts have moved on a stock: upgrades, downgrades, initiations and target changes. | [variable (reference: $0.06)](https://sandbaseai.github.io/cli/?model=benzinga%2Fcalendar-ratings#inspect) |
| [`benzinga/calendar-ratings-analysts`](../models/benzinga/calendar-ratings-analysts.md) | Use to resolve an analyst by name, or to judge how accurate a particular analyst has been, and to get the id you then pass to… | [variable (reference: $0.06)](https://sandbaseai.github.io/cli/?model=benzinga%2Fcalendar-ratings-analysts#inspect) |
| [`benzinga/calendar-ratings-firms`](../models/benzinga/calendar-ratings-firms.md) | Use to enumerate the covering firms or to turn a firm name into the id that calendar/ratings filters on as parameters[firm_id]. | [variable (reference: $0.06)](https://sandbaseai.github.io/cli/?model=benzinga%2Fcalendar-ratings-firms#inspect) |
| [`benzinga/calendar-removed`](../models/benzinga/calendar-removed.md) | Use when you keep a copy of the ratings or M&A calendar and need to know which previously returned events have since been withdrawn, which… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=benzinga%2Fcalendar-removed#inspect) |
| [`benzinga/news-press-releases`](../models/benzinga/news-press-releases.md) | Use this for company-issued announcements as distributed over the wires (PRNewswire, Globe Newswire, Business Wire, ACCESS Newswire,… | [variable (reference: $0.03)](https://sandbaseai.github.io/cli/?model=benzinga%2Fnews-press-releases#inspect) |
| [`benzinga/news-removed`](../models/benzinga/news-removed.md) | Use this when you keep a copy of Benzinga news and need to know which stories have been withdrawn so you can drop them, which Schedule… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=benzinga%2Fnews-removed#inspect) |
| [`benzinga/news-search`](../models/benzinga/news-search.md) | Use for what was reported about a company or subject, and when. | [variable (reference: $0.06)](https://sandbaseai.github.io/cli/?model=benzinga%2Fnews-search#inspect) |
| [`benzinga/news-wiims`](../models/benzinga/news-wiims.md) | Use this to answer why a stock moved: WIIMs are the short attributed explanations Benzinga files against a ticker's price action. | [variable (reference: $0.09)](https://sandbaseai.github.io/cli/?model=benzinga%2Fnews-wiims#inspect) |
| [`benzinga/signals-options-activity`](../models/benzinga/signals-options-activity.md) | Use for positioning: large directional bets before a catalyst. | [variable (reference: $0.09)](https://sandbaseai.github.io/cli/?model=benzinga%2Fsignals-options-activity#inspect) |

## Quick start

[Preview `benzinga/calendar-consensus-ratings` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=benzinga%2Fcalendar-consensus-ratings) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "benzinga/calendar-consensus-ratings"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
