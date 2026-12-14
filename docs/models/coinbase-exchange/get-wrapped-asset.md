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

Supply, staking yield and conversion rate of a Coinbase wrapped asset such as cbETH (`GET /wrapped-assets/{id}` and `GET /wrapped-assets/{id}/conversion-rate`). Only the assets the exchange wraps exist (currently CBETH); anything else is `not_found`.

### When to use

The cbETH:ETH conversion rate, APY and circulating supply.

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

### Notes

- Data comes from Coinbase Exchange and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/coinbase-exchange/get-wrapped-asset.json`](../../../catalog/models/coinbase-exchange/get-wrapped-asset.json) · Store page: https://www.sandbase.ai/model/coinbase-exchange/get-wrapped-asset
