# EUR-Lex Tenders API: pricing, parameters and code examples

`eur-lex/tenders-tenders` · data API · EUR-Lex · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Search EU public procurement notices on TED (Tenders Electronic Daily) by full-text words, buyer country, CPV code, publication date range and notice kind (contract notice / award / prior information), or a raw TED…

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eur-lex/tenders-tenders"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eur-lex/tenders-tenders', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eur-lex/tenders-tenders", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eur-lex/tenders-tenders", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/eur-lex/tenders-tenders` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cpv` | string |  | CPV code, e.g. 72000000 (IT services). Pattern: ^[0-9]{8}$.  |
| `page` | number |  | Page.  |
| `text` | string |  | Words searched in the notice full text (all must match, stemmed by TED). Wrap a span in double quotes for an exact phrase, e.g. "Immersive Labs"; bare words and quoted phrases can be mixed.  |
| `limit` | number |  | Limit.  |
| `query` | string |  | Raw TED expert query, e.g. `buyer-name~("Deutsche Bahn")`; combined with the other filters using AND.  |
| `scope` | string |  | `active` (default): TED's non-archived notices, further restricted to competition notices whose deadline for receipt of tenders or requests is today (UTC) or later; notices without a submission deadline (awards,…  |
| `country` | string |  | Buyer country, ISO 3166-1 alpha-2 or alpha-3.  |
| `notice_type` | string |  | Notice type.  |
| `published_after` | string |  | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `published_before` | string |  | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |

## Details

The EUR-Lex Tenders Tenders API searches European public procurement notices published on Tenders Electronic Daily (TED). It returns notice details including publication numbers, buyer information, CPV classification codes, deadlines, estimated values, and direct TED links. Requests require at least one filter criterion such as text keywords, country codes, CPV codes, publication dates, or raw TED expert queries.

### Use cases

- Track active European procurement competitions within specific IT or construction CPV categories.
- Monitor newly published public tender opportunities from specific buyer countries.
- Retrieve contract award notices and planning documents within defined date ranges.
- Run complex procurement queries targeting specific buyers using raw TED search syntax.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eur-lex/tenders-tenders" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | Buyer country, ISO 3166-1 alpha-2 or alpha-3. |
| `cpv` | string | No | CPV code, e.g. 72000000 (IT services). Pattern: ^[0-9]{8}$. |
| `limit` | number | No | Limit. |
| `notice_type` | string | No | Notice type. |
| `page` | number | No | Page. |
| `published_after` | string | No | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `published_before` | string | No | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `query` | string | No | Raw TED expert query, e.g. `buyer-name~("Deutsche Bahn")`; combined with the other filters using AND. |
| `scope` | string | No | `active` (default): TED's non-archived notices, further restricted to competition notices whose deadline for receipt of tenders or requests is today (UTC) or later; notices without a submission deadline (awards, planning) are kept. `all`: every notice, including expired ones. |
| `text` | string | No | Words searched in the notice full text (all must match, stemmed by TED). Wrap a span in double quotes for an exact phrase, e.g. "Immersive Labs"; bare words and quoted phrases can be mixed. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "a412dc0e085a954e2df47e2bd8dfd11ac23fdf40e2786e55393c646aaaee01f3",
      "capability": "tenders/tenders",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: invalid input: give at least one filter: `text`, `query`, `country`, `cpv`, `published_after`, `published_before` ...",
        "status": 400
      },
      "feedbackRef": "a2v-iXLyJpL",
      "feedbackToken": "v1.WyJhNDEyZGMwZTA4NWE5NTRlMmRmNDdlMmJkOGRmZDExYWMyM2ZkZjQwZTI3ODZlNTUzOTNjNjQ2YWFhZWUwMWYzIiwiZXUtaW5zdGl0dXRpb25zLWxhdy1ldXItbGV4LW9mZmljaWFsIiwidGVuZGVycy...",
      "provider": "eu-institutions-law-eur-lex-official",
      "providerRequestId": "849e7a49-420c-4a05-a34a-e158505b7628",
      "workflowRunId": "849e7a49-420c-4a05-a34a-e158505b7628"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | A list containing the execution results or error details for the tender search request. |
| `alexandria[].alexandriaId` | The unique internal identifier assigned to this query execution. |
| `alexandria[].capability` | The capability name corresponding to the invoked endpoint, in this case 'tenders/tenders'. |
| `alexandria[].error.code` | A short machine-readable string identifying the error category when a query fails. |
| `alexandria[].error.message` | A descriptive message explaining why the query failed, such as missing required filter criteria. |
| `alexandria[].error.status` | The HTTP status code associated with the error condition (e.g., 400). |
| `alexandria[].provider` | The identifier of the underlying upstream service provider handling the query. |
| `alexandria[].workflowRunId` | The unique execution identifier for the backend workflow run. |

### Notes

- Requests require at least one search filter; sending an empty body returns a 400 'invalid_option' error.
- Date parameters `published_after` and `published_before` require the YYYY-MM-DD format, while `cpv` requires an 8-digit numeric string.
- By default, `scope` is set to 'active' to return only competitions with current deadlines, planning notices, and awards; set it to 'all' to include expired tenders.
- To fetch complete details for a specific notice returned by a search, use the [eur-lex/tenders-tender](/apis/eur-lex/tenders-tender) endpoint.
- Data comes from EUR-Lex and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eur-lex/tenders-tenders.json`](../../../catalog/models/eur-lex/tenders-tenders.json) · Store page: https://www.sandbase.ai/model/eur-lex/tenders-tenders
