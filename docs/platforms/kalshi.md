# Kalshi API: 27 endpoints with pricing and code examples

Call 27 Kalshi endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Kalshi in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Kalshi%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`kalshi/candlesticks`](../models/kalshi/candlesticks.md) | Get historical price candlesticks and trade volume for a specific Kalshi market ticker over time. | [$0.010209 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kalshi%2Fcandlesticks#inspect) |
| [`kalshi/category-tags`](../models/kalshi/category-tags.md) | List all Kalshi market tags organized by category without requiring any request parameters. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kalshi%2Fcategory-tags#inspect) |
| [`kalshi/combo-collections`](../models/kalshi/combo-collections.md) | List rule sets for Kalshi combos, including leg limits and eligible events. Supply an optional page token to browse multi-page results. | [$0.009584 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kalshi%2Fcombo-collections#inspect) |
| [`kalshi/combo-events`](../models/kalshi/combo-events.md) | List combo events from Kalshi with pagination support. Accepts an optional page token to browse sequential pages of results. | [$0.009584 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kalshi%2Fcombo-events#inspect) |
| [`kalshi/event-detail`](../models/kalshi/event-detail.md) | Retrieve comprehensive details for a specific Kalshi event along with all of its underlying contract markets using an event ticker or URL. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kalshi%2Fevent-detail#inspect) |
| [`kalshi/events`](../models/kalshi/events.md) | List prediction market events from Kalshi with contract previews and metadata. Filter events by status or series ticker, and traverse… | [$0.010209 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kalshi%2Fevents#inspect) |
| [`kalshi/exchange-schedule`](../models/kalshi/exchange-schedule.md) | Retrieve the weekly operating schedule, standard trading sessions, and planned maintenance windows for the Kalshi exchange. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kalshi%2Fexchange-schedule#inspect) |
| [`kalshi/exchange-status`](../models/kalshi/exchange-status.md) | Get the operational status of the Kalshi platform, including overall trading availability and segment-specific states without passing any… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kalshi%2Fexchange-status#inspect) |
| [`kalshi/fee-changes`](../models/kalshi/fee-changes.md) | List historical and scheduled fee adjustments across Kalshi market series, ordered from newest to oldest, with an optional result limit. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kalshi%2Ffee-changes#inspect) |
| [`kalshi/incentive-programs`](../models/kalshi/incentive-programs.md) | List liquidity and volume reward programs on Kalshi filtered by program status and result limit. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kalshi%2Fincentive-programs#inspect) |
| [`kalshi/incentive-schedules`](../models/kalshi/incentive-schedules.md) | List active recurring trading reward schedules on Kalshi, including eligible market series, reward amounts, and evaluation window durations. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kalshi%2Fincentive-schedules#inspect) |
| [`kalshi/leaderboard`](../models/kalshi/leaderboard.md) | Get rankings for top Kalshi traders sorted by projected profit and loss, trading volume, or count of markets traded. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kalshi%2Fleaderboard#inspect) |
| [`kalshi/live-prices`](../models/kalshi/live-prices.md) | Look up the underlying asset price history tracked by a Kalshi event using its ticker or URL. Returns up to 300 historical price points… | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kalshi%2Flive-prices#inspect) |
| [`kalshi/live-score`](../models/kalshi/live-score.md) | Get the current or final score and game status for an athletic event using a milestone identifier. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kalshi%2Flive-score#inspect) |
| [`kalshi/markets`](../models/kalshi/markets.md) | Get Kalshi Markets from Kalshi. Returns the official Kalshi API response unchanged. | [$0.02 per call](https://sandbaseai.github.io/cli/?model=kalshi%2Fmarkets#inspect) |
| [`kalshi/markets-by-ticker`](../models/kalshi/markets-by-ticker.md) | Get Market Price from Kalshi. Returns the official Kalshi API response unchanged. | [$0.02 per call](https://sandbaseai.github.io/cli/?model=kalshi%2Fmarkets-by-ticker#inspect) |
| [`kalshi/markets-orderbook`](../models/kalshi/markets-orderbook.md) | Get Kalshi Market OrderBook from Kalshi. Returns the official Kalshi API response unchanged. | [$0.02 per call](https://sandbaseai.github.io/cli/?model=kalshi%2Fmarkets-orderbook#inspect) |
| [`kalshi/milestones`](../models/kalshi/milestones.md) | List scheduled games, elections, earnings reports, and other milestones starting from a specific date. Filter results by category,… | [$0.009584 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kalshi%2Fmilestones#inspect) |
| [`kalshi/play-by-play`](../models/kalshi/play-by-play.md) | Get chronological play-by-play events and period scores for a specific sports game. Requires a milestone ID identifying the game. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kalshi%2Fplay-by-play#inspect) |
| [`kalshi/search`](../models/kalshi/search.md) | Search Kalshi events by keyword to inspect active markets, traded contract volumes, and series metadata. | [$0.010209 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kalshi%2Fsearch#inspect) |
| [`kalshi/series`](../models/kalshi/series.md) | List Kalshi market series with their recurrence frequencies, tags, and resolution sources. Filter by category and adjust the maximum… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kalshi%2Fseries#inspect) |
| [`kalshi/series-detail`](../models/kalshi/series-detail.md) | Get regulatory terms, settlement sources, and trading prohibitions for a specific Kalshi market series using its ticker. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kalshi%2Fseries-detail#inspect) |
| [`kalshi/sport-filters`](../models/kalshi/sport-filters.md) | List all sports, competitions, leagues, and available market types offered on Kalshi without requiring any input parameters. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kalshi%2Fsport-filters#inspect) |
| [`kalshi/structured-targets`](../models/kalshi/structured-targets.md) | List teams, players, performers, companies, and other named entities tied to Kalshi prediction markets, with optional filters by… | [$0.009584 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kalshi%2Fstructured-targets#inspect) |
| [`kalshi/trader-profile`](../models/kalshi/trader-profile.md) | Get public profile information, social metrics, and trading activity for a specific Kalshi user by their username or profile link. | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kalshi%2Ftrader-profile#inspect) |
| [`kalshi/trades`](../models/kalshi/trades.md) | Get Kalshi Trades from Kalshi. Returns the official Kalshi API response unchanged. | [$0.02 per call](https://sandbaseai.github.io/cli/?model=kalshi%2Ftrades#inspect) |
| [`kalshi/weather-index`](../models/kalshi/weather-index.md) | Get minute-by-minute temperature index readings for a specified city over a selected lookback window. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kalshi%2Fweather-index#inspect) |

## Quick start

[Preview `kalshi/candlesticks` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=kalshi%2Fcandlesticks) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kalshi/candlesticks", "ticker": "KXFEDDECISION-27JAN-H25"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
