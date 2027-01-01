# mempool.space API: 10 endpoints with pricing and code examples

Call 10 mempool.space endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`mempool-space/address-transactions`](../models/mempool-space/address-transactions.md) | Listing payments into or out of an address, finding when it first or last moved funds, or paging through its full history. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mempool-space%2Faddress-transactions#inspect) |
| [`mempool-space/address-utxos`](../models/mempool-space/address-utxos.md) | Seeing which coins an address can still spend, their sizes and ages. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mempool-space%2Faddress-utxos#inspect) |
| [`mempool-space/block-transactions`](../models/mempool-space/block-transactions.md) | Listing what a block contains or finding its coinbase transaction. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mempool-space%2Fblock-transactions#inspect) |
| [`mempool-space/blocks`](../models/mempool-space/blocks.md) | Seeing the latest blocks and current chain height, who mined recent blocks, or scanning a height range. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mempool-space%2Fblocks#inspect) |
| [`mempool-space/fees`](../models/mempool-space/fees.md) | Choosing a fee rate for a new transaction or judging whether a pending transaction's fee rate will confirm soon. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mempool-space%2Ffees#inspect) |
| [`mempool-space/get-address`](../models/mempool-space/get-address.md) | Checking an address's balance or whether it has received or spent anything. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mempool-space%2Fget-address#inspect) |
| [`mempool-space/get-block`](../models/mempool-space/get-block.md) | Looking up a block's time, miner pool, fees or confirmations, or resolving a height to its hash. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mempool-space%2Fget-block#inspect) |
| [`mempool-space/get-transaction`](../models/mempool-space/get-transaction.md) | Checking whether a payment confirmed and how deeply, who paid whom and how much, or the fee a transaction paid. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mempool-space%2Fget-transaction#inspect) |
| [`mempool-space/mempool`](../models/mempool-space/mempool.md) | Gauging congestion: how many vbytes are queued above a given fee rate, or how large the backlog is. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mempool-space%2Fmempool#inspect) |
| [`mempool-space/transaction-outspends`](../models/mempool-space/transaction-outspends.md) | Following funds forward: which transaction spent a given output, whether a payment's coins have moved, or which outputs of a transaction… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mempool-space%2Ftransaction-outspends#inspect) |

## Quick start

[Preview `mempool-space/address-transactions` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=mempool-space%2Faddress-transactions) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mempool-space/address-transactions", "address_param": "12cbQLTFMXRnSzktFkuoG3eHoMeFtpTu3S"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
