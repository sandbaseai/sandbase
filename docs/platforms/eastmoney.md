# Eastmoney API: 23 endpoints with pricing and code examples

Call 23 Eastmoney endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Eastmoney in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Eastmoney%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`data-eastmoney/announcements`](../models/data-eastmoney/announcements.md) | Get corporate announcements and regulatory filings for an A-share stock by security code, including notice titles, timestamps, and direct… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-eastmoney%2Fannouncements#inspect) |
| [`data-eastmoney/broker-branch-rankings`](../models/data-eastmoney/broker-branch-rankings.md) | Most active broker seats; chain `dept_code` into broker_branch_trades. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-eastmoney%2Fbroker-branch-rankings#inspect) |
| [`data-eastmoney/broker-branch-trades`](../models/data-eastmoney/broker-branch-trades.md) | Follow a broker seat from leaderboard_stock (`dept_code`) across time. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-eastmoney%2Fbroker-branch-trades#inspect) |
| [`data-eastmoney/leaderboard-daily`](../models/data-eastmoney/leaderboard-daily.md) | Which stocks made the 龙虎榜 on a given day. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-eastmoney%2Fleaderboard-daily#inspect) |
| [`data-eastmoney/leaderboard-stock`](../models/data-eastmoney/leaderboard-stock.md) | After leaderboard_daily, to see which broker branches bought and sold. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-eastmoney%2Fleaderboard-stock#inspect) |
| [`data-eastmoney/leaderboard-stock-history`](../models/data-eastmoney/leaderboard-stock-history.md) | How often and when a stock has been on the leaderboard; chain each `trade_date` into leaderboard_stock. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-eastmoney%2Fleaderboard-stock-history#inspect) |
| [`data-eastmoney/leaderboard-stock-rankings`](../models/data-eastmoney/leaderboard-stock-rankings.md) | Which stocks are most frequently on the 龙虎榜 recently. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-eastmoney%2Fleaderboard-stock-rankings#inspect) |
| [`data-eastmoney/quote`](../models/data-eastmoney/quote.md) | Price and trading data for known codes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-eastmoney%2Fquote#inspect) |
| [`data-eastmoney/search-securities`](../models/data-eastmoney/search-securities.md) | Start here when you only know a company name or a partial code; then call quote, leaderboard_stock_history or announcements with the… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-eastmoney%2Fsearch-securities#inspect) |
| [`eastmoney/a-share-limit-pool`](../models/eastmoney/a-share-limit-pool.md) | Which Chinese stocks hit limit-up or limit-down today or on a recent day, how strongly they are sealed, consecutive limit-up streaks (连板),… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=eastmoney%2Fa-share-limit-pool#inspect) |
| [`eastmoney/a-share-market-breadth`](../models/eastmoney/a-share-market-breadth.md) | How the Chinese stock market is doing today: how many A-shares rose or fell, how many hit limit-up or limit-down, the up/down distribution. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=eastmoney%2Fa-share-market-breadth#inspect) |
| [`eastmoney/a-share-money-flow`](../models/eastmoney/a-share-money-flow.md) | Where money moved in a Chinese stock: main-force or institutional net inflow, big-order versus retail flow by day, for a code such as… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=eastmoney%2Fa-share-money-flow#inspect) |
| [`eastmoney/community-posts`](../models/eastmoney/community-posts.md) | Get stock community discussion posts from EastMoney's Guba forum related to the stock screening topic (znxg). Returns posts with title,… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=eastmoney%2Fcommunity-posts#inspect) |
| [`eastmoney/filter-conditions`](../models/eastmoney/filter-conditions.md) | Get the full hierarchical tree of filter conditions available for stock or fund screening. Returns all categories (范围, 基本面, 行情技术面, 消息面,… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=eastmoney%2Ffilter-conditions#inspect) |
| [`eastmoney/filter-conditions-fundamentals`](../models/eastmoney/filter-conditions-fundamentals.md) | Get filter conditions related to fundamentals: valuation (PE, PB), per-share metrics (EPS, BPS), profitability (ROE, net profit), revenue… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=eastmoney%2Ffilter-conditions-fundamentals#inspect) |
| [`eastmoney/filter-conditions-news`](../models/eastmoney/filter-conditions-news.md) | Get filter conditions related to news and events: major announcements (限售解禁, 定向增发, 资产重组), institutional attention (调研, 评级, 持股比例), and… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=eastmoney%2Ffilter-conditions-news#inspect) |
| [`eastmoney/filter-conditions-popularity`](../models/eastmoney/filter-conditions-popularity.md) | Get filter conditions related to popularity ranking (股吧人气排名, 粉丝占比) and limit-up (涨停) status including 首板, 连板, and consecutive limit-up days. | [$0.03 per call](https://sandbaseai.github.io/cli/?model=eastmoney%2Ffilter-conditions-popularity#inspect) |
| [`eastmoney/filter-conditions-range`](../models/eastmoney/filter-conditions-range.md) | Get filter conditions related to listing scope and range: market type (沪市/深市/创业板/科创板/北交所), listing time, concepts, and index membership. | [$0.03 per call](https://sandbaseai.github.io/cli/?model=eastmoney%2Ffilter-conditions-range#inspect) |
| [`eastmoney/filter-conditions-technical`](../models/eastmoney/filter-conditions-technical.md) | Get filter conditions related to technical analysis and K-line patterns: MACD (golden/death cross, divergence), KDJ, moving averages,… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=eastmoney%2Ffilter-conditions-technical#inspect) |
| [`eastmoney/hot-conditions`](../models/eastmoney/hot-conditions.md) | Get curated hot screening conditions that are currently trending on EastMoney's stock screener. Each condition includes a title, full… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=eastmoney%2Fhot-conditions#inspect) |
| [`eastmoney/real-time-hot-queries`](../models/eastmoney/real-time-hot-queries.md) | Get real-time hot search query recommendations from the platform. Recommendations are popular screening queries users can try. Also… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=eastmoney%2Freal-time-hot-queries#inspect) |
| [`eastmoney/screen-stocks`](../models/eastmoney/screen-stocks.md) | Search for stocks using natural language or filter conditions on EastMoney's AI stock screener. Accepts Chinese or symbolic queries like… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=eastmoney%2Fscreen-stocks#inspect) |
| [`eastmoney/stock-detail`](../models/eastmoney/stock-detail.md) | Get details for a specific stock by searching its code through the AI stock screener. Returns the stock's market data including latest… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=eastmoney%2Fstock-detail#inspect) |

## Quick start

[Preview `data-eastmoney/announcements` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=data-eastmoney%2Fannouncements) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-eastmoney/announcements", "code": "000504"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
