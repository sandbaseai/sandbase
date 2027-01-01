# NFL.com API: 6 endpoints with pricing and code examples

Call 6 NFL.com endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nfl/injury-report`](../models/nfl/injury-report.md) | Pull weekly NFL player practice participation details and game status designations by season, week, season type, and team abbreviation. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nfl%2Finjury-report#inspect) |
| [`nfl/news`](../models/nfl/news.md) | Pull recent NFL.com news articles, web links, and summaries. Filter by content or team tag slug and paginate results with limit and cursor… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nfl%2Fnews#inspect) |
| [`nfl/schedule`](../models/nfl/schedule.md) | The user asks what games are on in a week, when a club plays, or the scores of a past week. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nfl%2Fschedule#inspect) |
| [`nfl/standings`](../models/nfl/standings.md) | The user asks who leads a division, a club's record, or playoff clinches for a given week. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nfl%2Fstandings#inspect) |
| [`nfl/team-roster`](../models/nfl/team-roster.md) | The user asks for a team's roster, depth or who plays a position for a club. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nfl%2Fteam-roster#inspect) |
| [`nfl/teams`](../models/nfl/teams.md) | Resolve a club name or abbreviation to its UUID before calling team_roster or injury_report, or list the league. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nfl%2Fteams#inspect) |

## Quick start

[Preview `nfl/injury-report` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nfl%2Finjury-report) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nfl/injury-report"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
