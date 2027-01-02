# Verisign RDAP Nameserver Lookup API: pricing, parameters and code examples

`rdap-verisign/nameserver-lookup` · data API · Verisign RDAP · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/verisign-rdap.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=rdap-verisign%2Fnameserver-lookup#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Resolve the nameservers[] returned by domain_lookup to their registry glue addresses.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=rdap-verisign%2Fnameserver-lookup#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=rdap-verisign%2Fnameserver-lookup#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "rdap-verisign/nameserver-lookup", "host": "dns1.p01.nsone.net"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('rdap-verisign/nameserver-lookup', {'host': 'dns1.p01.nsone.net'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("rdap-verisign/nameserver-lookup", {
  "host": "dns1.p01.nsone.net"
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
	result, err := c.Run(ctx, "rdap-verisign/nameserver-lookup", sandbase.Params{
		"host": "dns1.p01.nsone.net",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/rdap-verisign/nameserver-lookup` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `host` | string | yes | Nameserver host name, e.g. nsg1.namebrightdns.com or a.gtld-servers.net. Case-insensitive.  |

## Details

This API retrieves registry RDAP records and glue records for nameserver hosts registered under Verisign top-level domains (.com, .net, .cc, and .name). It requires a single nameserver host name as input and returns its registered IPv4 and IPv6 addresses along with registry metadata.

### Use cases

- Resolving authoritative nameserver hostnames from domain lookups to their official registry glue IP addresses.
- Verifying that a nameserver's IPv4 and IPv6 glue records are correctly configured at the registry level.
- Auditing nameserver infrastructure updates by checking the registry last-modified timestamp.
- Confirming that an in-bailiwick host object exists within the relevant Verisign registry before assigning it to a domain.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/rdap-verisign/nameserver-lookup" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"host": "a.gtld-servers.net"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `host` | string | Yes | Nameserver host name, e.g. nsg1.namebrightdns.com or a.gtld-servers.net. Case-insensitive. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "host": "a.gtld-servers.net",
  "ipv4": [
    "192.5.6.30"
  ],
  "ipv6": [
    "2001:503:A83E:0:0:0:2:30"
  ],
  "observed_at_ms": 1798474982666,
  "rdap_updated_at": "2026-12-28T16:22:48Z",
  "source_url": "https://rdap.verisign.com/net/v1/nameserver/a.gtld-servers.net",
  "tld": "net"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `host` | The nameserver hostname queried from the registry. |
| `ipv4[]` | IPv4 glue addresses registered for the nameserver host. |
| `ipv6[]` | IPv6 glue addresses registered for the nameserver host. |
| `observed_at_ms` | Unix timestamp in milliseconds representing when the lookup was recorded. |
| `rdap_updated_at` | ISO 8601 UTC timestamp indicating when the nameserver object was last updated in the registry. |
| `source_url` | The direct Verisign RDAP endpoint URL used to retrieve this nameserver record. |
| `tld` | The top-level domain registry where the nameserver host object is maintained (such as net or com). |

### Notes

- The host parameter is case-insensitive but must represent a host object registered in its own matching Verisign TLD (.com, .net, .cc, or .name).
- If the requested nameserver host is not registered as an object in the corresponding registry, the API returns a not_found error.
- Use this endpoint to resolve nameservers returned in the response of [rdap-verisign/domain-lookup](domain-lookup.md).
- Data comes from Verisign RDAP and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/rdap-verisign/nameserver-lookup.json`](../../../catalog/models/rdap-verisign/nameserver-lookup.json) · Store page: https://www.sandbase.ai/model/rdap-verisign/nameserver-lookup
