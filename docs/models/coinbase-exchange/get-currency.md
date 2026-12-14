# Coinbase Exchange Get Currency API: pricing, parameters and code examples

`coinbase-exchange/get-currency` · data API · Coinbase Exchange · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Networks and precision of an asset before interpreting sizes or addresses.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coinbase-exchange/get-currency", "currency_id": "list_currencies"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('coinbase-exchange/get-currency', {'currency_id': 'list_currencies'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("coinbase-exchange/get-currency", {
  "currency_id": "list_currencies"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "coinbase-exchange/get-currency", sandbase.Params{
	"currency_id": "list_currencies",
})
```

Same call via the path form: `POST /v1/api/coinbase-exchange/get-currency` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `currency_id` | string | yes | Currency id as listed by `list_currencies`, e.g. `BTC`, `USD`. Case-insensitive. Pattern: ^[A-Za-z0-9]{1,20}$.  |

## Details

One currency's definition (`GET /currencies/{currency_id}`): name, status, minimum size and precision, type, convertible-to list, and every supported network with contract address, confirmations and withdrawal limits. Unknown ids are `not_found`.

### When to use

Networks and precision of an asset before interpreting sizes or addresses.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/coinbase-exchange/get-currency" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"currency_id": "list_currencies"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `currency_id` | string | Yes | Currency id as listed by `list_currencies`, e.g. `BTC`, `USD`. Case-insensitive. Pattern: ^[A-Za-z0-9]{1,20}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "convertible_to": [],
  "default_network": "bitcoin",
  "details": {
    "crypto_address_link": "https://live.blockcypher.com/btc/address/{{address}}",
    "crypto_transaction_link": "https://live.blockcypher.com/btc/tx/{{txId}}",
    "display_name": null,
    "group_types": [
      "btc"
    ],
    "max_withdrawal_amount": 2400,
    "min_withdrawal_amount": 0.0001,
    "network_confirmations": 2,
    "processing_time_seconds": null,
    "push_payment_methods": [
      "crypto"
    ],
    "sort_order": 20,
    "symbol": "₿",
    "type": "crypto"
  },
  "display_name": "BTC",
  "id": "BTC",
  "max_precision": "0.00000001",
  "message": null,
  "min_size": "0.00000001",
  "name": "Bitcoin",
  "observed_at_ms": 1790268887908,
  "source_url": "https://api.exchange.coinbase.com/currencies/BTC",
  "status": "online",
  "supported_networks": [
    {
      "contract_address": null,
      "crypto_address_link": "https://arbiscan.io/address/{{address}}",
      "crypto_transaction_link": "https://arbiscan.io/tx/{{txId}}",
      "destination_tag_regex": null,
      "id": "arbitrum",
      "is_evm_network": true,
      "max_withdrawal_amount": 200,
      "min_withdrawal_amount": 2e-05,
      "name": "Arbitrum",
      "network_confirmations": null,
      "processing_time_seconds": null,
      "status": "online"
    }
  ]
}
```

### Notes

- Data comes from Coinbase Exchange and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/coinbase-exchange/get-currency.json`](../../../catalog/models/coinbase-exchange/get-currency.json) · Store page: https://www.sandbase.ai/model/coinbase-exchange/get-currency
