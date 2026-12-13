# Discogs Search API: pricing, parameters and code examples

`discogs/search` · data API · Discogs · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Search the Discogs database for releases, masters, artists or labels by free text, artist, release title, track, label, catalog number or barcode, optionally narrowed by year, format, country, genre and style.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "discogs/search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('discogs/search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("discogs/search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "discogs/search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/discogs/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Result page, 1-based.  |
| `type` | string |  | Restrict results to one record type. Omit for all types.  |
| `year` | string |  | Release year.  |
| `catno` | string |  | Catalog number as printed, e.g. `PB 41447` or `WARPLP92`.  |
| `genre` | string |  | Genre, e.g. `Electronic`, `Rock`, `Jazz`.  |
| `label` | string |  | Label name.  |
| `query` | string |  | Free-text query matched against artist, title, label and catalog number.  |
| `style` | string |  | Style, e.g. `Techno`, `Alternative Rock`.  |
| `track` | string |  | Track title.  |
| `artist` | string |  | Artist name.  |
| `format` | string |  | Format name, e.g. `Vinyl`, `CD`, `Cassette`, `LP`, `7"`.  |
| `barcode` | string |  | Barcode digits, e.g. `724355295323`.  |
| `country` | string |  | Country as Discogs spells it, e.g. `US`, `UK`, `Germany`, `Japan`.  |
| `per_page` | number |  | Results per page, 1 to 100.  |
| `release_title` | string |  | Release title.  |

## Details

This API searches the Discogs database for releases, masters, artists, or labels and returns matching catalog entries with their entity types, titles, and IDs. Requests require at least one primary search parameter such as query, artist, release_title, track, label, catno, or barcode. You can optionally narrow matches by year, format, country, genre, or style.

### Use cases

- Look up release IDs by barcode scanned from physical vinyl or CD packaging.
- Locate a specific vinyl pressing by searching catalog number and country of release.
- Find an artist or record label identifier to retrieve their complete catalog.
- Search for master recordings by song title filtered by genre and musical style.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/discogs/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `artist` | string | No | Artist name. |
| `barcode` | string | No | Barcode digits, e.g. `724355295323`. |
| `catno` | string | No | Catalog number as printed, e.g. `PB 41447` or `WARPLP92`. |
| `country` | string | No | Country as Discogs spells it, e.g. `US`, `UK`, `Germany`, `Japan`. |
| `format` | string | No | Format name, e.g. `Vinyl`, `CD`, `Cassette`, `LP`, `7"`. |
| `genre` | string | No | Genre, e.g. `Electronic`, `Rock`, `Jazz`. |
| `label` | string | No | Label name. |
| `page` | number | No | Result page, 1-based. |
| `per_page` | number | No | Results per page, 1 to 100. |
| `query` | string | No | Free-text query matched against artist, title, label and catalog number. |
| `release_title` | string | No | Release title. |
| `style` | string | No | Style, e.g. `Techno`, `Alternative Rock`. |
| `track` | string | No | Track title. |
| `type` | string | No | Restrict results to one record type. Omit for all types. |
| `year` | string | No | Release year. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "4967261017b3c31d3af8e9acdb66e64a88a45fac07dee08e2bee933543f5decb",
      "capability": "releases/search",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: invalid input: provide at least one of `query`, `artist`, `release_title`, `track`, `label`, `catno` or `barcode`",
        "status": 400
      },
      "feedbackRef": "azslEeYkRBH",
      "feedbackToken": "v1.WyI0OTY3MjYxMDE3YjNjMzFkM2FmOGU5YWNkYjY2ZTY0YTg4YTQ1ZmFjMDdkZWUwOGUyYmVlOTMzNTQzZjVkZWNiIiwiZGlzY29ncy1jb20iLCJyZWxlYXNlcy9zZWFyY2giLDE3OTcxNjc3OTNd.MbdD5...",
      "provider": "discogs-com",
      "providerRequestId": "4e933bd3-7d2a-46ba-8d7a-1f3bd21d31a2",
      "workflowRunId": "4e933bd3-7d2a-46ba-8d7a-1f3bd21d31a2"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique alphanumeric identifier for the execution record. |
| `alexandria[].capability` | Name of the invoked operation, such as releases/search. |
| `alexandria[].error.code` | Machine-readable error identifier indicating the cause of failure. |
| `alexandria[].error.message` | Text description explaining why the input was rejected and which fields are required. |
| `alexandria[].error.status` | HTTP status code integer representing the error state. |
| `alexandria[].provider` | Identifier string for the upstream data provider. |
| `alexandria[].workflowRunId` | UUID tracking the specific workflow execution instance. |

### Notes

- Requests must supply at least one of query, artist, release_title, track, label, catno, or barcode; passing an empty request results in a 400 error.
- Results are paginated using 1-based page numbers via page and page sizes between 1 and 100 via per_page.
- Data comes from Discogs and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/discogs/search.json`](../../../catalog/models/discogs/search.json) · Store page: https://www.sandbase.ai/model/discogs/search
