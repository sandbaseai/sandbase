# OpenLigaDB API: 7 endpoints with pricing and code examples

Call 7 OpenLigaDB endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`openligadb-de/current-matchday`](../models/openligadb-de/current-matchday.md) | Use before matches for questions about this weekend's or the latest 1. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=openligadb-de%2Fcurrent-matchday#inspect) |
| [`openligadb-de/leagues`](../models/openligadb-de/leagues.md) | Use first when you do not know a competition's shortcut or which seasons OpenLigaDB holds: query bundesliga with season 2026 lists bl1,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=openligadb-de%2Fleagues#inspect) |
| [`openligadb-de/match`](../models/openligadb-de/match.md) | Use to refresh or detail one Bundesliga, 3. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=openligadb-de%2Fmatch#inspect) |
| [`openligadb-de/matches`](../models/openligadb-de/matches.md) | Use for a Spieltag's results with goal scorers (Torschützen) or for upcoming fixtures: pass matchday (current_matchday gives the current… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=openligadb-de%2Fmatches#inspect) |
| [`openligadb-de/table`](../models/openligadb-de/table.md) | Use for current or past standings of German football (Fußball, soccer) leagues: bl1 (1. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=openligadb-de%2Ftable#inspect) |
| [`openligadb-de/teams`](../models/openligadb-de/teams.md) | Use to list who plays in a Bundesliga, 3. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=openligadb-de%2Fteams#inspect) |
| [`openligadb-de/top-scorers`](../models/openligadb-de/top-scorers.md) | Use for who leads a scoring chart (Torjägerliste) or how many goals a player has scored in a competition this season. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=openligadb-de%2Ftop-scorers#inspect) |

## Quick start

[Preview `openligadb-de/current-matchday` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=openligadb-de%2Fcurrent-matchday) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openligadb-de/current-matchday", "league": "bl1"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
