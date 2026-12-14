# Coinbase Exchange Get Wrapped Asset API: pricing, parameters and code examples

`coinbase-exchange/get-wrapped-asset` · data API · Coinbase Exchange · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

The cbETH:ETH conversion rate, APY and circulating supply.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coinbase-exchange/get-wrapped-asset", "wrapped_asset_id": "CBETH"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('coinbase-exchange/get-wrapped-asset', {'wrapped_asset_id': 'CBETH'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("coinbase-exchange/get-wrapped-asset", {
  "wrapped_asset_id": "CBETH"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "coinbase-exchange/get-wrapped-asset", sandbase.Params{
	"wrapped_asset_id": "CBETH",
})
```

Same call via the path form: `POST /v1/api/coinbase-exchange/get-wrapped-asset` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `wrapped_asset_id` | string | yes | Wrapped asset id, e.g. `CBETH`. Case-insensitive. Pattern: ^[A-Za-z0-9]{1,20}$.  |

## Details

Returns supply metrics, annual percentage yield, and conversion rates for a specific Coinbase-wrapped asset. It requires a single wrapped asset identifier, such as CBETH, passed in the request.

### Use cases

- Calculate the current exchange ratio between a wrapped token like cbETH and its underlying native asset.
- Display real-time staking yield estimates and redemption wait times in portfolio trackers.
- Monitor circulating versus total token supply for liquidity and on-chain collateral risk management.
- Value wrapped asset balances in accounting systems based on the latest conversion rate.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/coinbase-exchange/get-wrapped-asset" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"wrapped_asset_id": "CBETH"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `wrapped_asset_id` | string | Yes | Wrapped asset id, e.g. `CBETH`. Case-insensitive. Pattern: ^[A-Za-z0-9]{1,20}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "apy": "0.026",
  "circulating_supply": "171456.445075513769498388",
  "conversion_rate": "1.146491448299568",
  "conversion_rate_now": "1.146491448299567979",
  "conversion_rate_url": "https://api.exchange.coinbase.com/wrapped-assets/CBETH/conversion-rate",
  "id": "CBETH",
  "observed_at_ms": 1797196851683,
  "redeem_time_estimate_days": "32.58",
  "source_url": "https://api.exchange.coinbase.com/wrapped-assets/CBETH",
  "total_supply": "373334.0782232124394134"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | Identifier code of the wrapped asset, such as CBETH. |
| `apy` | Estimated annualized staking yield as a decimal string (for example, 0.026 represents 2.6%). |
| `conversion_rate` | Exchange rate of one unit of the wrapped asset to its underlying asset, formatted as a string. |
| `conversion_rate_now` | High-precision current exchange rate of the wrapped asset against the underlying asset. |
| `circulating_supply` | Current circulating supply of the wrapped asset expressed as an exact decimal string. |
| `total_supply` | Total supply of the wrapped asset including locked or uncirculated units. |
| `redeem_time_estimate_days` | Estimated duration in days required to complete an unwrap or redemption request. |
| `observed_at_ms` | Timestamp representing when these metrics were recorded, in Unix milliseconds. |

### Notes

- The `wrapped_asset_id` parameter is case-insensitive, accepts alphanumeric values up to 20 characters, and only supports assets officially wrapped by Coinbase (such as CBETH).
- Requesting an unsupported or non-wrapped asset ID will result in a not found error.
- To retrieve market pricing or trading volume for the wrapped asset against other currencies, use [coinbase-exchange/get-ticker](/apis/coinbase-exchange/get-ticker) or [coinbase-exchange/get-product](/apis/coinbase-exchange/get-product).
- Data comes from Coinbase Exchange and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/coinbase-exchange/get-wrapped-asset.json`](../../../catalog/models/coinbase-exchange/get-wrapped-asset.json) · Store page: https://www.sandbase.ai/model/coinbase-exchange/get-wrapped-asset
