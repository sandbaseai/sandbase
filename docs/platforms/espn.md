# ESPN API: 22 endpoints with pricing and code examples

Call 22 ESPN endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`espn/athlete-gamelog`](../models/espn/athlete-gamelog.md) | Get game-by-game stats for an athlete with monthly breakdowns, totals, and averages. Stats labels are sport-specific. Each game includes… | $0.06 per call |
| [`espn/athlete-overview`](../models/espn/athlete-overview.md) | Get comprehensive athlete data including season/career stats, fantasy projections, recent news, awards, and expert analysis. Stats labels… | $0.03 per call |
| [`espn/athlete-profile`](../models/espn/athlete-profile.md) | Get detailed athlete profile including biographical info, team, injuries, contracts, and status. Returns physical attributes, career… | $0.03 per call |
| [`espn/boxscore`](../models/espn/boxscore.md) | Get player-level box score stats for a game (shots on goal, passing/rushing/receiving yards, points, rebounds, strikeouts, saves) to audit… | about $0.01 per call |
| [`espn/event`](../models/espn/event.md) | Read a specific game/match (status, score, team statistics, goals with scorers and assists, cards, substitutions, recent form,… | about $0.01 per call |
| [`espn/futures`](../models/espn/futures.md) | Read current betting odds (American format) for a team or player to win a title, make the Final Four or playoffs, win a conference or an… | about $0.01 per call |
| [`espn/injuries`](../models/espn/injuries.md) | Check NHL, NFL, NBA, MLB or WNBA injuries (Out, IR, day-to-day, questionable) before a game, for tonight's clubs, fantasy lineups or… | about $0.01 per call |
| [`espn/leaders`](../models/espn/leaders.md) | Find a football (soccer) league's top scorers or assist leaders (Torjäger, Golden Boot race) for the current or a past season; feed… | about $0.01 per call |
| [`espn/leagues`](../models/espn/leagues.md) | Start here to discover `sport` and `league` slugs before calling scoreboard, teams, standings or search. | about $0.01 per call |
| [`espn/news`](../models/espn/news.md) | Get latest news articles and headlines for a specific league. Returns articles with full metadata including categories, images, and links. | $0.03 per call |
| [`espn/player`](../models/espn/player.md) | Read a player's bio and season-by-season statistics after finding the athlete_id in roster or search. | about $0.01 per call |
| [`espn/player-season-stats`](../models/espn/player-season-stats.md) | Read a football (soccer) player's season line in one competition (appearances, minutes, goals, assists, shots, cards, saves), e.g. | about $0.01 per call |
| [`espn/power-index`](../models/espn/power-index.md) | Read ESPN's BPI/FPI rating, projected record, projected tournament seed/S-curve position, playoff and title probabilities for a league or… | about $0.01 per call |
| [`espn/roster`](../models/espn/roster.md) | Get athlete_id values and roster details for a team; feed athlete_id to `player`. | about $0.01 per call |
| [`espn/scoreboard`](../models/espn/scoreboard.md) | Get live scores, final results, and upcoming fixtures for any supported league. | $0.03 per call |
| [`espn/search`](../models/espn/search.md) | Search for athletes and teams across all sports. Returns matching results with IDs for use in other endpoints. When type filter is… | $0.06 per call |
| [`espn/search-news`](../models/espn/search-news.md) | Search ESPN news articles about a topic within a league using the site's article search. | $0.03 per call |
| [`espn/standings`](../models/espn/standings.md) | Get current standings/rankings for a league, organized by conference/division with full statistics. Season type '2' returns regular season… | $0.03 per call |
| [`espn/team`](../models/espn/team.md) | Read a team's record, standing and next fixture by team_id. | about $0.01 per call |
| [`espn/team-roster`](../models/espn/team-roster.md) | Get full roster for a team including player profiles, injuries, and contract details. Each athlete includes biographical info, position,… | $0.03 per call |
| [`espn/team-schedule`](../models/espn/team-schedule.md) | List a team's fixtures and results with event_ids for `event`. | about $0.01 per call |
| [`espn/teams`](../models/espn/teams.md) | Get all teams for a given league with IDs, names, logos, and links. Returns a complete roster of teams participating in the specified… | $0.03 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/athlete-gamelog", "league": "nba", "athlete_id": "1966"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
