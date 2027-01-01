# Cito API: 78 endpoints with pricing and code examples

Call 78 Cito endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Cito in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Cito%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price |
|---|---|---|
| [`cito/cod-match`](../models/cito/cod-match.md) | Get one Call of Duty match: teams, score, tournament and each map with its mode and score. | variable (reference: $0.004) |
| [`cito/cod-match-player-stats`](../models/cito/cod-match-player-stats.md) | Get every player's totals in one Call of Duty match: kills, deaths, K/D and damage. | variable (reference: $0.004) |
| [`cito/cod-matches-past`](../models/cito/cod-matches-past.md) | List completed Call of Duty esports matches, newest first, with the series score and winner. | variable (reference: $0.004) |
| [`cito/cod-matches-upcoming`](../models/cito/cod-matches-upcoming.md) | List scheduled Call of Duty League and CoD esports matches, soonest first. | variable (reference: $0.004) |
| [`cito/cod-player-stats`](../models/cito/cod-player-stats.md) | Get one Call of Duty pro player's statistics by season, team and mode: K/D, damage and mode-specific stats. | variable (reference: $0.004) |
| [`cito/cod-standings`](../models/cito/cod-standings.md) | Get the current Call of Duty League standings: rank, CDL points, and match and map records per team. | variable (reference: $0.004) |
| [`cito/cod-team-map-stats`](../models/cito/cod-team-map-stats.md) | Get one Call of Duty team's pick, ban and win rates by map and mode. | variable (reference: $0.004) |
| [`cito/cod-team-record`](../models/cito/cod-team-record.md) | Get one Call of Duty team's match and map record. | variable (reference: $0.004) |
| [`cito/cod-tournament-matches`](../models/cito/cod-tournament-matches.md) | List the matches of one Call of Duty tournament. | variable (reference: $0.004) |
| [`cito/cod-tournaments`](../models/cito/cod-tournaments.md) | List Call of Duty tournaments (CDL Majors, Championship, Challengers) with ids, season and dates, for cod/tournament-matches. | variable (reference: $0.004) |
| [`cito/cs2-event`](../models/cito/cs2-event.md) | Get one Counter-Strike 2 tournament: dates, location, tier, LAN or online, format (stages and series lengths), prize pool and its… | variable (reference: $0.004) |
| [`cito/cs2-event-matches`](../models/cito/cs2-event-matches.md) | List every match of one Counter-Strike 2 tournament, scheduled, live and finished, with stage, teams, series score and maps. | variable (reference: $0.004) |
| [`cito/cs2-match`](../models/cito/cs2-match.md) | Get one Counter-Strike 2 match with a scoreboard for each map: map name, round score and halves, winner, who picked it, and every player's… | variable (reference: $0.004) |
| [`cito/cs2-match-player-stats`](../models/cito/cs2-match-player-stats.md) | Get every player's statistics on each map of one Counter-Strike 2 match as flat rows keyed by mapId, with CT-side and T-side splits… | variable (reference: $0.004) |
| [`cito/cs2-matches-past`](../models/cito/cs2-matches-past.md) | List finished professional Counter-Strike 2 matches, newest first: series score, winner, each map's name and round score, and the veto. | variable (reference: $0.004) |
| [`cito/cs2-matches-upcoming`](../models/cito/cs2-matches-upcoming.md) | List scheduled professional Counter-Strike 2 matches, soonest first: tournament, stage, teams, start time, series length and broadcast… | variable (reference: $0.004) |
| [`cito/cs2-player-stats`](../models/cito/cs2-player-stats.md) | Get one Counter-Strike 2 player's career totals and a stat line for each map played, newest first, with the map name, so recent form on… | variable (reference: $0.004) |
| [`cito/cs2-search`](../models/cito/cs2-search.md) | Find the Cito id or slug of a Counter-Strike 2 team, player, tournament or match by name, to pass to the other cs2 capabilities. | variable (reference: $0.004) |
| [`cito/cs2-team-map-stats`](../models/cito/cs2-team-map-stats.md) | Get one Counter-Strike 2 team's record on each map: played, won, win rate, pick rate, rounds and CT and T win rates. | variable (reference: $0.004) |
| [`cito/dota2-match`](../models/cito/dota2-match.md) | Get one Dota 2 series: teams, score, tournament and each game. | variable (reference: $0.004) |
| [`cito/dota2-match-player-stats`](../models/cito/dota2-match-player-stats.md) | Get every player's line in one Dota 2 series: hero, kills, deaths, assists, GPM, XPM, damage, tower damage and last hits at 10 minutes. | variable (reference: $0.004) |
| [`cito/dota2-matches-past`](../models/cito/dota2-matches-past.md) | List recent professional Dota 2 series, newest first, with the series score and winner; series still being played show as live. | variable (reference: $0.004) |
| [`cito/dota2-matches-upcoming`](../models/cito/dota2-matches-upcoming.md) | List scheduled professional Dota 2 series, soonest first, with tournament, stage and teams. | variable (reference: $0.004) |
| [`cito/dota2-player-stats`](../models/cito/dota2-player-stats.md) | Get one Dota 2 pro player's aggregate statistics and percentiles: KDA, GPM, XPM, damage and most-played heroes. | variable (reference: $0.004) |
| [`cito/dota2-rankings`](../models/cito/dota2-rankings.md) | Get the current Dota 2 team ranking: rank, team and region. | variable (reference: $0.004) |
| [`cito/dota2-search`](../models/cito/dota2-search.md) | Find the Cito id or slug of a Dota 2 team, player, tournament or match by name, for the other dota2 capabilities. | variable (reference: $0.004) |
| [`cito/dota2-team-stats`](../models/cito/dota2-team-stats.md) | Get one Dota 2 team's aggregate statistics: record, win rate, game length, kills and objectives. | variable (reference: $0.004) |
| [`cito/dota2-tournament-matches`](../models/cito/dota2-tournament-matches.md) | List the series of one Dota 2 tournament, played and scheduled. | variable (reference: $0.004) |
| [`cito/dota2-tournaments`](../models/cito/dota2-tournaments.md) | List Dota 2 tournaments with their slugs, prize pool and dates, for dota2/tournament-matches. | variable (reference: $0.004) |
| [`cito/fortnite-player-profile`](../models/cito/fortnite-player-profile.md) | Get one Fortnite competitive player's profile: org, region, earnings and tournament record. | variable (reference: $0.004) |
| [`cito/fortnite-player-tournaments`](../models/cito/fortnite-player-tournaments.md) | List one Fortnite competitive player's tournament placements and earnings, newest first. | variable (reference: $0.004) |
| [`cito/fortnite-pro-rankings`](../models/cito/fortnite-pro-rankings.md) | Rank Fortnite competitive players by Cito's power-ranking score from recent placements and earnings. | variable (reference: $0.004) |
| [`cito/fortnite-search`](../models/cito/fortnite-search.md) | Find a Fortnite competitive player, org or tournament by name, for the other fortnite capabilities. | variable (reference: $0.004) |
| [`cito/fortnite-top-earners`](../models/cito/fortnite-top-earners.md) | Rank Fortnite competitive players by career prize earnings, with wins, top-10 finishes and average placement. | variable (reference: $0.004) |
| [`cito/fortnite-tournament-leaderboard`](../models/cito/fortnite-tournament-leaderboard.md) | Get the final leaderboard of one Fortnite tournament: placement, players, points and earnings. | variable (reference: $0.004) |
| [`cito/fortnite-tournaments`](../models/cito/fortnite-tournaments.md) | List Fortnite competitive tournaments and cups with ids and region, for fortnite/tournament-leaderboard. | variable (reference: $0.004) |
| [`cito/lol-match`](../models/cito/lol-match.md) | Get one League of Legends match: teams, score, format, tournament and its games. | variable (reference: $0.004) |
| [`cito/lol-match-player-stats`](../models/cito/lol-match-player-stats.md) | Get every player's line in each game of one League of Legends match: champion, kills, deaths, assists, CS, gold and damage. | variable (reference: $0.004) |
| [`cito/lol-matches-past`](../models/cito/lol-matches-past.md) | List completed professional League of Legends matches, newest first, with each team's score and the winner. | variable (reference: $0.004) |
| [`cito/lol-matches-upcoming`](../models/cito/lol-matches-upcoming.md) | List scheduled professional League of Legends matches across every league (LCK, LPL, LEC, LCS and more), soonest first. | variable (reference: $0.004) |
| [`cito/lol-player-stats`](../models/cito/lol-player-stats.md) | Get one League of Legends pro player's statistics: games, win rate, KDA, CS per minute, damage and vision. | variable (reference: $0.004) |
| [`cito/lol-search`](../models/cito/lol-search.md) | Find the Cito id or slug of a League of Legends esports player, team or tournament by name, for the other lol capabilities. | variable (reference: $0.004) |
| [`cito/lol-standings`](../models/cito/lol-standings.md) | Get the current standings table of one League of Legends league: rank, wins and losses per team. | variable (reference: $0.004) |
| [`cito/lol-team-stats`](../models/cito/lol-team-stats.md) | Get one League of Legends team's statistics: record, win rate, game length and objective control. | variable (reference: $0.004) |
| [`cito/lol-tournament-matches`](../models/cito/lol-tournament-matches.md) | List the matches of one League of Legends tournament, played and scheduled. | variable (reference: $0.004) |
| [`cito/mma-bouts`](../models/cito/mma-bouts.md) | List bouts from non-UFC promotions, scheduled and fought, with fighters, weight class, result and method. | variable (reference: $0.004) |
| [`cito/mma-fighter`](../models/cito/mma-fighter.md) | Get one fighter's non-UFC career: record by promotion and the link to their UFC profile. | variable (reference: $0.004) |
| [`cito/mma-fighter-fights`](../models/cito/mma-fighter-fights.md) | List every non-UFC bout one fighter fought, newest first, with opponent, promotion, result and method. | variable (reference: $0.004) |
| [`cito/mma-search`](../models/cito/mma-search.md) | Find a fighter or event across PFL, Bellator, ONE, RIZIN, PRIDE, Strikeforce and other non-UFC promotions by name, for mma/fighter. | variable (reference: $0.004) |
| [`cito/tennis-match`](../models/cito/tennis-match.md) | Get one tennis match: players, score by set, round, surface, tournament and outcome. | variable (reference: $0.004) |
| [`cito/tennis-match-stats`](../models/cito/tennis-match-stats.md) | Get serve and return statistics for both players of one tennis match, for the match and each set. | variable (reference: $0.004) |
| [`cito/tennis-matches-past`](../models/cito/tennis-matches-past.md) | List finished ATP, WTA, Challenger and ITF matches, newest first, with the score by set. | variable (reference: $0.004) |
| [`cito/tennis-matches-upcoming`](../models/cito/tennis-matches-upcoming.md) | List scheduled ATP, WTA, Challenger and ITF matches, soonest first, with tournament, round, surface and players. | variable (reference: $0.004) |
| [`cito/tennis-player`](../models/cito/tennis-player.md) | Get one tennis player's profile: country, age, hand and current ranking. | variable (reference: $0.004) |
| [`cito/tennis-player-search`](../models/cito/tennis-player-search.md) | Find an ATP or WTA player's Cito id by name, for the other tennis capabilities. | variable (reference: $0.004) |
| [`cito/tennis-player-stats`](../models/cito/tennis-player-stats.md) | Get one tennis player's career and season serve, return and pressure statistics. | variable (reference: $0.004) |
| [`cito/tennis-rankings`](../models/cito/tennis-rankings.md) | Get the latest ATP or WTA singles ranking: rank, player and points. | variable (reference: $0.004) |
| [`cito/ufc-bout`](../models/cito/ufc-bout.md) | Get one UFC bout: fighters with their weigh-ins, result, method, round, time, judges' scorecards and event. | variable (reference: $0.004) |
| [`cito/ufc-bout-stats`](../models/cito/ufc-bout-stats.md) | Get each fighter's totals in one UFC bout, or in one round: strikes landed and attempted by target, takedowns, knockdowns, control time. | variable (reference: $0.004) |
| [`cito/ufc-event-bouts`](../models/cito/ufc-event-bouts.md) | Get every bout on one UFC card: fighters, weight class, card order, and the winner, method, round and time once fought. | variable (reference: $0.004) |
| [`cito/ufc-events-past`](../models/cito/ufc-events-past.md) | List completed UFC events, newest first. | variable (reference: $0.004) |
| [`cito/ufc-events-upcoming`](../models/cito/ufc-events-upcoming.md) | List scheduled UFC events and cards, soonest first, with venue and location. | variable (reference: $0.004) |
| [`cito/ufc-fighter`](../models/cito/ufc-fighter.md) | Get one UFC fighter's profile: bio, record, division, ranking and stat summary. | variable (reference: $0.004) |
| [`cito/ufc-fighter-fights`](../models/cito/ufc-fighter-fights.md) | List one UFC fighter's fights, newest first, with opponent, result, method and round. | variable (reference: $0.004) |
| [`cito/ufc-fighter-stats`](../models/cito/ufc-fighter-stats.md) | Get one UFC fighter's striking, grappling, accuracy, defense, win-method, target and position statistics. | variable (reference: $0.004) |
| [`cito/ufc-rankings`](../models/cito/ufc-rankings.md) | Get the current UFC rankings in every division, champion included. | variable (reference: $0.004) |
| [`cito/ufc-search`](../models/cito/ufc-search.md) | Find the Cito slug or id of a UFC fighter, event or bout by name, for the other ufc capabilities. | variable (reference: $0.004) |
| [`cito/valorant-event-matches`](../models/cito/valorant-event-matches.md) | List the matches of one Valorant event, played and scheduled. | variable (reference: $0.004) |
| [`cito/valorant-events`](../models/cito/valorant-events.md) | List Valorant events and tournaments with their ids, dates and prize pool, for valorant/event-matches. | variable (reference: $0.004) |
| [`cito/valorant-match`](../models/cito/valorant-match.md) | Get one Valorant match: teams, series score, event, stage and veto. | variable (reference: $0.004) |
| [`cito/valorant-match-maps`](../models/cito/valorant-match-maps.md) | Get each map of one Valorant match: score, halves, duration, agent picks and every player's box score. | variable (reference: $0.004) |
| [`cito/valorant-matches-past`](../models/cito/valorant-matches-past.md) | List completed professional Valorant matches, newest first, with the series score; valorant/match-maps has each map. | variable (reference: $0.004) |
| [`cito/valorant-matches-upcoming`](../models/cito/valorant-matches-upcoming.md) | List scheduled professional Valorant matches, soonest first, with event, stage and teams. | variable (reference: $0.004) |
| [`cito/valorant-player-matches`](../models/cito/valorant-player-matches.md) | List one Valorant pro player's recent matches, newest first. | variable (reference: $0.004) |
| [`cito/valorant-players`](../models/cito/valorant-players.md) | Find Valorant pro players by handle, with country, team and role, for valorant/player-matches. | variable (reference: $0.004) |
| [`cito/valorant-rankings`](../models/cito/valorant-rankings.md) | Get the latest regional Valorant team ranking: rank, team and points. | variable (reference: $0.004) |
| [`cito/valorant-team-matches`](../models/cito/valorant-team-matches.md) | List one Valorant team's recent and scheduled matches. | variable (reference: $0.004) |
| [`cito/valorant-teams`](../models/cito/valorant-teams.md) | Find Valorant teams by name, with region and active roster, for valorant/team-matches. | variable (reference: $0.004) |

## Quick start

[Preview `cito/cod-match` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=cito%2Fcod-match) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cito/cod-match", "match_id": "13480"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
