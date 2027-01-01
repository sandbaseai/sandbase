# Bluesky User Search API (bluesky/search-users): pricing, parameters and code examples

`bluesky/search-users` · data API · Bluesky · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bluesky.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bluesky%2Fsearch-users#inspect)

**Price:** variable (reference: $0.00197) · **Modes:** sync

Search Bluesky user accounts by matching query terms against display names, handles, and profile bios.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00197**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bluesky%2Fsearch-users#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bluesky%2Fsearch-users#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bluesky/search-users", "query": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bluesky/search-users', {'query': 'coffee'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bluesky/search-users", {
  "query": "coffee"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "bluesky/search-users", sandbase.Params{
		"query": "coffee",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bluesky/search-users` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Words to match against account names, handles and bios, e.g. "coffee".  |
| `cursor` | string |  | Opaque pagination cursor from a previous response's nextCursor. Omit for the first page.  |

## Details

This endpoint returns matching Bluesky accounts based on a text query. Each result includes the user's decentralized identifier (DID), handle, display name, profile bio, avatar image link, and registration timestamp. Requests require a query string and optionally accept a pagination cursor.

### Use cases

- Find relevant creator profiles on Bluesky matching specific topic keywords.
- Locate user accounts by exact or partial handle names.
- Discover niche communities and accounts mentioning targeted terms in their profile bios.
- Extract account metadata including profile descriptions and avatars for directory listings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bluesky/search-users" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Words to match against account names, handles and bios, e.g. "coffee". |
| `cursor` | string | No | Opaque pagination cursor from a previous response's nextCursor. Omit for the first page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "nextCursor": "cur__C6jiS3Escy8RDrAJygc5w",
    "users": [
      {
        "avatarUrl": "https://cdn.bsky.app/img/avatar/plain/did:plc:moqrpvw3s7l3eh7bjfmnkkwm/bafkreig5oexf57gjmcaza4lgbyxrx6vochpvzgljmkyh7da6pbah6ahmxu",
        "createdUtc": 1690221911,
        "description": "🔞NSFW🔞 (They, Them)\nNSFW art so 18+ Only. Minors will be blocked.\n☆.｡• http://patreon.com/CoffeeSoda ｡•.☆\n\n-ˋˏ https://coffeesoda.art ˎˊ-\n\n- Coffee Sex Toy! ...",
        "displayName": "CoffeeSoda",
        "handle": "coffeesoda.art",
        "id": "did:plc:moqrpvw3s7l3eh7bjfmnkkwm"
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether matching accounts were returned. |
| `data.nextCursor` | Pagination token used to retrieve the next page of results. |
| `data.users[].id` | The decentralized identifier (DID) of the user account. |
| `data.users[].handle` | The account handle on Bluesky. |
| `data.users[].displayName` | The display name shown on the user's profile. |
| `data.users[].description` | The bio or description text from the user's profile. |
| `data.users[].avatarUrl` | Direct URL pointing to the user's avatar image. |
| `data.users[].createdUtc` | Account registration time as a Unix epoch timestamp in seconds. |

### Notes

- Provide search terms in the query parameter to match against names, handles, and profile descriptions.
- Omit the cursor parameter for the initial request, then pass the returned nextCursor value to fetch subsequent pages.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00197 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bluesky/search-users.json`](../../../catalog/models/bluesky/search-users.json) · Store page: https://www.sandbase.ai/model/bluesky/search-users
