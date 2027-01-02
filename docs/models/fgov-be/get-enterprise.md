# Belgium Federal Government Enterprise Details API: pricing, parameters and code examples

`fgov-be/get-enterprise` · data API · Belgium Federal Government · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/belgium-federal-government.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=fgov-be%2Fget-enterprise#inspect)

**Price:** variable (reference: $0.002) · **Modes:** sync

Verifying a Belgian company's official legal name, active status, legal situation, start date, registered address, and contact details via KBO/CBE.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=fgov-be%2Fget-enterprise#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=fgov-be%2Fget-enterprise#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fgov-be/get-enterprise", "enterprise_number": "BE 0202239951"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fgov-be/get-enterprise', {'enterprise_number': 'BE 0202239951'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("fgov-be/get-enterprise", {
  "enterprise_number": "BE 0202239951"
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
	result, err := c.Run(ctx, "fgov-be/get-enterprise", sandbase.Params{
		"enterprise_number": "BE 0202239951",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/fgov-be/get-enterprise` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `enterprise_number` | string | yes | 10-digit Belgian KBO/CBE enterprise number (e.g. 0202239951 or 0202.239.951; dots/BE prefix stripped).  |

## Details

This API retrieves official registration details for a Belgian business from the Crossroads Bank for Enterprises (KBO/CBE). It takes a single 10-digit Belgian enterprise number as input. The returned data includes the organization's legal name, active status, legal situation, incorporation date, registered address, and public registry URL.

### Use cases

- Verifying active legal registration during onboarding for Belgian business clients or vendors.
- Validating registered corporate addresses and phone numbers for Know Your Customer (KYC) workflows.
- Checking company establishment dates and legal situation history for business credit risk evaluations.
- Retrieving direct links to official KBO/CBE public registry pages for compliance recordkeeping.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fgov-be/get-enterprise" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"enterprise_number": "0202.239.951"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `enterprise_number` | string | Yes | 10-digit Belgian KBO/CBE enterprise number (e.g. 0202239951 or 0202.239.951; dots/BE prefix stripped). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "address": "Boulevard du Roi AlbertII 27 1030 Schaerbeek Since December 14, 1999",
  "enterprise_number": "0202.239.951",
  "legal_situation": "Normal situationSince July 19, 1930",
  "name": "PROXIMUSName in French, since June 22, 2015PROXIMUSName in Dutch, since June 22, 2015",
  "phone": "022024111 Since December 14, 1999(1)",
  "start_date": "July 19, 1930",
  "status": "Active",
  "url": "https://kbopub.economie.fgov.be/kbopub/toonondernemingps.html?ondernemingsnummer=0202239951&lang=en"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `enterprise_number` | The 10-digit Belgian enterprise number, formatted with dot separators. |
| `name` | Official legal name of the entity, including language designations and effective dates. |
| `status` | Current operational status of the business, such as 'Active'. |
| `legal_situation` | Legal condition of the business along with the date it took effect. |
| `start_date` | The founding or registration date of the enterprise. |
| `address` | Official registered street address, postal code, municipality, and effective date. |
| `phone` | Registered contact telephone number and the date it became effective. |
| `url` | Direct link to the enterprise record on the public KBO/CBE portal. |

### Notes

- The input enterprise_number accepts standard 10-digit numeric strings with or without formatting dots (e.g., '0202.239.951' or '0202239951').
- Text fields such as 'address', 'name', 'legal_situation', and 'phone' concatenate the primary value with historical date notes (e.g., 'Since December 14, 1999').
- For broader economic indicators and national metrics rather than individual corporate lookups, use [fgov-be/search-statistics](search-statistics.md).
- Data comes from Belgium Federal Government and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fgov-be/get-enterprise.json`](../../../catalog/models/fgov-be/get-enterprise.json) · Store page: https://www.sandbase.ai/model/fgov-be/get-enterprise
