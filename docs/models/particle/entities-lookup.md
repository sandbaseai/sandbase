# Particle Entities Lookup API: pricing, parameters and code examples

`particle/entities-lookup` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use when you hold a LinkedIn slug, a handle, a domain, a ticker or a CIK and need the Particle person or company: the reverse of the external-links capabilities.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/entities-lookup", "identifier": "<identifier>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/entities-lookup', {'identifier': '<identifier>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/entities-lookup", {
  "identifier": "<identifier>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/entities-lookup", sandbase.Params{
	"identifier": "<identifier>",
})
```

Same call via the path form: `POST /v1/api/particle/entities-lookup` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `type` | string |  | Restrict to people or companies.  |
| `platform` | string |  | Restrict to one platform: any slug the external-links capabilities report, or the company namespaces domain, ticker, sec and wikidata. Omit to match on any platform.  |
| `identifier` | string | yes | One or more external identifiers, comma-separated, up to 100: LinkedIn slugs, social handles, domains, tickers, SEC CIKs, Wikidata QIDs. A profile URL works in place of a bare handle.  |

## Details

The Particle Entities Lookup API resolves external identifiers to Particle people and company profiles. It requires at least one identifier, such as a social handle, profile URL, website domain, stock ticker, or SEC CIK, with optional filters for platform and entity type. The response returns an entry for each provided identifier containing match counts and matching entity objects.

### Use cases

- Convert company website domains or stock tickers into internal company records.
- Map LinkedIn profile URLs and social handles to podcast hosts or guests.
- Resolve SEC CIK filings to corporate entity profiles.
- Determine whether external IDs map to single or multiple entity profiles across the platform.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/entities-lookup" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"identifier": "<identifier>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `identifier` | string | Yes | One or more external identifiers, comma-separated, up to 100: LinkedIn slugs, social handles, domains, tickers, SEC CIKs, Wikidata QIDs. A profile URL works in place of a bare handle. |
| `platform` | string | No | Restrict to one platform: any slug the external-links capabilities report, or the company namespaces domain, ticker, sec and wikidata. Omit to match on any platform. |
| `type` | string | No | Restrict to people or companies. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "results": [
    {
      "identifier": "<identifier>",
      "match_count": 0,
      "matches": []
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results` | Array containing one lookup result object per identifier passed in the request. |
| `results[]` | An individual lookup result object pairing an input identifier with its matches. |
| `results[].identifier` | The external identifier string echoed back from the request. |
| `results[].match_count` | The integer count of entity records matching the specified identifier. |
| `results[].matches` | Array of entity records associated with the identifier, returning empty if unresolved. |

### Notes

- Accepts up to 100 comma-separated identifiers per request, including social handles, URLs, domains, tickers, CIKs, and Wikidata QIDs.
- Unresolved identifiers return an empty matches list with match_count set to 0.
- Results can be restricted to specific platforms (such as domain, ticker, sec, or wikidata) or entity types (person or company).
- To retrieve external identifiers from known entity profiles instead, refer to [particle/people-external-links](/apis/particle/people-external-links) and [particle/companies-external-links](/apis/particle/companies-external-links).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/entities-lookup.json`](../../../catalog/models/particle/entities-lookup.json) · Store page: https://www.sandbase.ai/model/particle/entities-lookup
