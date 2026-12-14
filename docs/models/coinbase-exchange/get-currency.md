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
  -d '{"model": "coinbase-exchange/get-currency", "currency_id": "BTC"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('coinbase-exchange/get-currency', {'currency_id': 'BTC'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("coinbase-exchange/get-currency", {
  "currency_id": "BTC"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "coinbase-exchange/get-currency", sandbase.Params{
	"currency_id": "BTC",
})
```

Same call via the path form: `POST /v1/api/coinbase-exchange/get-currency` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `currency_id` | string | yes | Currency id as listed by `list_currencies`, e.g. `BTC`, `USD`. Case-insensitive. Pattern: ^[A-Za-z0-9]{1,20}$.  |

## Details

This endpoint returns the complete configuration and metadata for a single currency using its unique currency identifier. The response details asset precision, transfer thresholds, and individual configuration profiles for each supported blockchain network.

### Use cases

- Look up minimum withdrawal thresholds and network confirmation requirements before submitting crypto transfer requests.
- Determine decimal precision rules to format currency amounts properly before placing exchange orders.
- Identify all supported blockchain networks and relevant token contract addresses for a given asset.
- Retrieve block explorer URL templates to construct live transaction and address tracking links.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/coinbase-exchange/get-currency" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"currency_id": "BTC"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `currency_id` | string | Yes | Currency id as listed by `list_currencies`, e.g. `BTC`, `USD`. Case-insensitive. Pattern: ^[A-Za-z0-9]{1,20}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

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
  "observed_at_ms": 1797263024670,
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

### Response fields

| Field | Meaning |
|---|---|
| `id` | The unique currency identifier, such as BTC or USD. |
| `status` | The overall operational status of the currency, such as online. |
| `min_size` | The smallest allowable order or increment size for the currency, represented as a decimal string. |
| `max_precision` | The maximum decimal precision supported for the currency. |
| `default_network` | The identifier of the default blockchain network used for handling the currency. |
| `supported_networks[].id` | The unique identifier of a specific supported blockchain network, such as arbitrum or bitcoin. |
| `supported_networks[].contract_address` | The smart contract address for the asset on the specified network, or null for native coins. |
| `supported_networks[].min_withdrawal_amount` | The minimum amount of the asset allowed per withdrawal on this specific network. |
| `supported_networks[].max_withdrawal_amount` | The maximum amount of the asset allowed per withdrawal on this specific network. |
| `supported_networks[].crypto_transaction_link` | A block explorer URL template containing a {{txId}} placeholder for viewing transaction status. |

### Notes

- The currency_id parameter accepts case-insensitive alphanumeric strings between 1 and 20 characters; to find valid IDs, consult [coinbase-exchange/list-currencies](/apis/coinbase-exchange/list-currencies).
- Unknown currency IDs return a not_found error message instead of an asset definition.
- Explorer URL patterns in crypto_address_link and crypto_transaction_link require substituting the {{address}} or {{txId}} template strings with actual values.
- Data comes from Coinbase Exchange and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/coinbase-exchange/get-currency.json`](../../../catalog/models/coinbase-exchange/get-currency.json) · Store page: https://www.sandbase.ai/model/coinbase-exchange/get-currency
