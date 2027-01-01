# Football-Data.co.uk API: 5 endpoints with pricing and code examples

Call 5 Football-Data.co.uk endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`football-data-co-uk/football-fixtures-get-fixtures`](../models/football-data-co-uk/football-fixtures-get-fixtures.md) | Use to inspect upcoming scheduled matches and opening odds across European leagues. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=football-data-co-uk%2Ffootball-fixtures-get-fixtures#inspect) |
| [`football-data-co-uk/football-leagues-list-leagues`](../models/football-data-co-uk/football-leagues-list-leagues.md) | Use first to discover league_page slugs (such as englandm.php or china.php) before calling list_seasons. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=football-data-co-uk%2Ffootball-leagues-list-leagues#inspect) |
| [`football-data-co-uk/football-leagues-list-seasons`](../models/football-data-co-uk/football-leagues-list-seasons.md) | Use to discover valid season_code and div_code values (main leagues) or extra_code values (extra leagues) before fetching match CSVs. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=football-data-co-uk%2Ffootball-leagues-list-seasons#inspect) |
| [`football-data-co-uk/football-matches-get-extra-league-matches`](../models/football-data-co-uk/football-matches-get-extra-league-matches.md) | Use for non-core global leagues like Chinese Super League (CHN), MLS (USA), Argentina (ARG), Brazil (BRA), or Japan (JPN). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=football-data-co-uk%2Ffootball-matches-get-extra-league-matches#inspect) |
| [`football-data-co-uk/football-matches-get-matches`](../models/football-data-co-uk/football-matches-get-matches.md) | Use for main European leagues (E0-E3, EC, SC0-SC3, D1-D2, I1-I2, SP1-SP2, F1-F2, N1, B1, P1, T1, G1). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=football-data-co-uk%2Ffootball-matches-get-matches#inspect) |

## Quick start

[Preview `football-data-co-uk/football-fixtures-get-fixtures` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=football-data-co-uk%2Ffootball-fixtures-get-fixtures) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "football-data-co-uk/football-fixtures-get-fixtures"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
