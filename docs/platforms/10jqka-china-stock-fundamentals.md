# 10jqka China Stock Fundamentals API: 4 endpoints with pricing and code examples

Call 4 10jqka China Stock Fundamentals endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`www-10jqka-com-cn/get-daily-kline`](../models/www-10jqka-com-cn/get-daily-kline.md) | Fetching recent daily price bars, trading volume, and turnover history for an A-share security. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=www-10jqka-com-cn%2Fget-daily-kline#inspect) |
| [`www-10jqka-com-cn/get-financial-indicators`](../models/www-10jqka-com-cn/get-financial-indicators.md) | Analyzing fundamental performance and key financial ratios of a mainland China A-share company by 6-digit code. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=www-10jqka-com-cn%2Fget-financial-indicators#inspect) |
| [`www-10jqka-com-cn/get-financial-statement`](../models/www-10jqka-com-cn/get-financial-statement.md) | Inspecting line-item balance sheet, income statement, or cash flow statement data for a mainland China A-share stock. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=www-10jqka-com-cn%2Fget-financial-statement#inspect) |
| [`www-10jqka-com-cn/search-stocks`](../models/www-10jqka-com-cn/search-stocks.md) | Resolving a company name, pinyin abbreviation, or partial ticker into a 10jqka stock code before fetching financial indicators,… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=www-10jqka-com-cn%2Fsearch-stocks#inspect) |

## Quick start

[Preview `www-10jqka-com-cn/get-daily-kline` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=www-10jqka-com-cn%2Fget-daily-kline) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "www-10jqka-com-cn/get-daily-kline", "code": "600519"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
