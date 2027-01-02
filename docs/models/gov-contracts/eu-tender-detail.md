# Government Contracts EU Tender Details API: pricing, parameters and code examples

`gov-contracts/eu-tender-detail` · data API · Government Contracts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/government-contracts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gov-contracts%2Feu-tender-detail#inspect)

**Price:** $0.002876 per run in this example (actual price may vary) · **Modes:** sync

Look up details for an EU public procurement notice using its TED notice number or URL. Returns buyer details, tender stages, contract values, and direct document links.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002876 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002876)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Feu-tender-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Feu-tender-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-contracts/eu-tender-detail", "publication_number": "https://ted.europa.eu/en/notice/-/detail/890500-2026"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gov-contracts/eu-tender-detail', {'publication_number': 'https://ted.europa.eu/en/notice/-/detail/890500-2026'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gov-contracts/eu-tender-detail", {
  "publication_number": "https://ted.europa.eu/en/notice/-/detail/890500-2026"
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
	result, err := c.Run(ctx, "gov-contracts/eu-tender-detail", sandbase.Params{
		"publication_number": "https://ted.europa.eu/en/notice/-/detail/890500-2026",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gov-contracts/eu-tender-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `publication_number` | string | yes | TED notice number such as 890500-2026, shown on the notice and in its ted.europa.eu address, or a link to the notice. A notice that does not exist returns an empty result.  |

## Details

This endpoint retrieves data for an individual European Union procurement notice. It requires a TED notice number or full notice link as input. Output includes contracting authority details, award amounts, CPV codes, and links to official PDF and XML files.

### Use cases

- Retrieve the awarded vendor and contract amount for a specific procurement procedure.
- Access direct links to official PDF and XML notice files for regulatory compliance archives.
- Verify the procurement stage and classification codes of specific public sector opportunities.
- Inspect buyer organization details and geographical locations across member states.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gov-contracts/eu-tender-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"publication_number": "890500-2026"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `publication_number` | string | Yes | TED notice number such as 890500-2026, shown on the notice and in its ted.europa.eu address, or a link to the notice. A notice that does not exist returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "eu_tender_detail",
  "platform": "gov_contracts",
  "results": {
    "attribution": "Tenders Electronic Daily (TED), Publications Office of the European Union (https://ted.europa.eu), CC BY 4.0 / CC0 metadata.",
    "buyer_city": "Valencia",
    "buyer_country": "ES",
    "buyer_name": "Presidencia de la Autoridad Portuaria de Valencia",
    "contract_natures": [
      "services"
    ],
    "cpv_codes": [
      "72224000"
    ],
    "currency": "EUR",
    "description": "Contratación de un servicio de Asistencia Técnica para la puesta en marcha y coordinación de los nuevos proyectos TIC 2026-27 de la Autoridad Portuaria de Va...",
    "license": "CC-BY-4.0 / CC0-1.0",
    "notice_type": "can-standard",
    "pdf_url": "https://ted.europa.eu/en/notice/890500-2026/pdf",
    "platform": "gov_contracts",
    "publication_number": "890500-2026",
    "published_at": "2026-12-22",
    "source": "eu_ted",
    "stage": "award",
    "title": "Servicio de Asistencia Técnica para la puesta en marcha y coordinación de proyectos TIC 2026-27",
    "url": "https://ted.europa.eu/en/notice/-/detail/890500-2026",
    "value_amount": 396000,
    "winner_countries": [
      "ES"
    ],
    "winner_name": "Infoport Valencia S.A.",
    "xml_url": "https://ted.europa.eu/en/notice/890500-2026/xml"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.publication_number` | The official TED notice identifier. |
| `results.title` | The official title of the procurement notice. |
| `results.stage` | The procurement phase, such as planning, tender, or award. |
| `results.buyer_name` | The name of the purchasing organization or authority. |
| `results.value_amount` | The monetary value of the contract in the listed currency. |
| `results.currency` | The currency code applied to the contract valuation. |
| `results.cpv_codes[]` | Common Procurement Vocabulary classification codes identifying the goods or services. |
| `results.winner_name` | The name of the awarded supplier or contractor. |
| `results.pdf_url` | Direct link to download the official notice as a PDF. |
| `results.xml_url` | Direct link to download the notice in machine-readable XML format. |

### Notes

- Accepts either a standardized TED notice number (such as 890500-2026) or a full notice web address.
- Returns an empty result if the requested notice identifier does not exist.
- Requires maintaining the attribution metadata included in the response row when displaying data.

### Pricing

$0.002876 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gov-contracts/eu-tender-detail.json`](../../../catalog/models/gov-contracts/eu-tender-detail.json) · Store page: https://www.sandbase.ai/model/gov-contracts/eu-tender-detail
