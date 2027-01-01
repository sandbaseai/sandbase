# ESPN API: 22 endpoints with pricing and code examples

Call 22 ESPN endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search ESPN in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22ESPN%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`espn/athlete-gamelog`](../models/espn/athlete-gamelog.md) | Get game-by-game stats for an athlete with monthly breakdowns, totals, and averages. Stats labels are sport-specific. Each game includes… | [$0.06 per call](https://sandbaseai.github.io/cli/?model=espn%2Fathlete-gamelog#inspect) |
| [`espn/athlete-overview`](../models/espn/athlete-overview.md) | Get comprehensive athlete data including season/career stats, fantasy projections, recent news, awards, and expert analysis. Stats labels… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=espn%2Fathlete-overview#inspect) |
| [`espn/athlete-profile`](../models/espn/athlete-profile.md) | Get detailed athlete profile including biographical info, team, injuries, contracts, and status. Returns physical attributes, career… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=espn%2Fathlete-profile#inspect) |
| [`espn/boxscore`](../models/espn/boxscore.md) | Get player-level box score stats for a game (shots on goal, passing/rushing/receiving yards, points, rebounds, strikeouts, saves) to audit… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=espn%2Fboxscore#inspect) |
| [`espn/event`](../models/espn/event.md) | Read a specific game/match (status, score, team statistics, goals with scorers and assists, cards, substitutions, recent form,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=espn%2Fevent#inspect) |
| [`espn/futures`](../models/espn/futures.md) | Read current betting odds (American format) for a team or player to win a title, make the Final Four or playoffs, win a conference or an… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=espn%2Ffutures#inspect) |
| [`espn/injuries`](../models/espn/injuries.md) | Check NHL, NFL, NBA, MLB or WNBA injuries (Out, IR, day-to-day, questionable) before a game, for tonight's clubs, fantasy lineups or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=espn%2Finjuries#inspect) |
| [`espn/leaders`](../models/espn/leaders.md) | Find a football (soccer) league's top scorers or assist leaders (Torjäger, Golden Boot race) for the current or a past season; feed… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=espn%2Fleaders#inspect) |
| [`espn/leagues`](../models/espn/leagues.md) | Start here to discover `sport` and `league` slugs before calling scoreboard, teams, standings or search. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=espn%2Fleagues#inspect) |
| [`espn/news`](../models/espn/news.md) | Get latest news articles and headlines for a specific league. Returns articles with full metadata including categories, images, and links. | [$0.03 per call](https://sandbaseai.github.io/cli/?model=espn%2Fnews#inspect) |
| [`espn/player`](../models/espn/player.md) | Read a player's bio and season-by-season statistics after finding the athlete_id in roster or search. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=espn%2Fplayer#inspect) |
| [`espn/player-season-stats`](../models/espn/player-season-stats.md) | Pull soccer player season metrics across offensive, defensive, and goalkeeping categories by athlete ID, league slug, and season year. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=espn%2Fplayer-season-stats#inspect) |
| [`espn/power-index`](../models/espn/power-index.md) | Read ESPN's BPI/FPI rating, projected record, projected tournament seed/S-curve position, playoff and title probabilities for a league or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=espn%2Fpower-index#inspect) |
| [`espn/roster`](../models/espn/roster.md) | Get athlete_id values and roster details for a team; feed athlete_id to `player`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=espn%2Froster#inspect) |
| [`espn/scoreboard`](../models/espn/scoreboard.md) | Get live scores, final results, and upcoming fixtures for any supported league. | [$0.03 per call](https://sandbaseai.github.io/cli/?model=espn%2Fscoreboard#inspect) |
| [`espn/search`](../models/espn/search.md) | Search for athletes and teams across all sports. Returns matching results with IDs for use in other endpoints. When type filter is… | [$0.06 per call](https://sandbaseai.github.io/cli/?model=espn%2Fsearch#inspect) |
| [`espn/search-news`](../models/espn/search-news.md) | Search ESPN news articles about a topic within a league using the site's article search. | [$0.03 per call](https://sandbaseai.github.io/cli/?model=espn%2Fsearch-news#inspect) |
| [`espn/standings`](../models/espn/standings.md) | Get current standings/rankings for a league, organized by conference/division with full statistics. Season type '2' returns regular season… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=espn%2Fstandings#inspect) |
| [`espn/team`](../models/espn/team.md) | Read a team's record, standing and next fixture by team_id. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=espn%2Fteam#inspect) |
| [`espn/team-roster`](../models/espn/team-roster.md) | Get full roster for a team including player profiles, injuries, and contract details. Each athlete includes biographical info, position,… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=espn%2Fteam-roster#inspect) |
| [`espn/team-schedule`](../models/espn/team-schedule.md) | List a team's fixtures and results with event_ids for `event`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=espn%2Fteam-schedule#inspect) |
| [`espn/teams`](../models/espn/teams.md) | Get all teams for a given league with IDs, names, logos, and links. Returns a complete roster of teams participating in the specified… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=espn%2Fteams#inspect) |

## Quick start

[Preview `espn/athlete-gamelog` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=espn%2Fathlete-gamelog) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/athlete-gamelog", "league": "nba", "athlete_id": "1966"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
