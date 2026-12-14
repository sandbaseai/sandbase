# SEC EDGAR Facts Status API: pricing, parameters and code examples

`sec-edgar/facts-status` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Before paging facts_list for a CIK, or to detect that a filer's facts changed.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/facts-status", "cik": "320193"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/facts-status', {'cik': '320193'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/facts-status", {
  "cik": "320193"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/facts-status", sandbase.Params{
	"cik": "320193",
})
```

Same call via the path form: `POST /v1/api/sec-edgar/facts-status` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string | yes | SEC Central Index Key, with or without leading zeros.  |

## Details

This API returns XBRL metadata, document size, and version verification details for an SEC filer's complete company facts document. It requires a Central Index Key (CIK) as input. The response provides content checksums, total fact and concept counts, filing date boundaries, and breakdowns across taxonomies and units.

### Use cases

- Checking whether a filer's XBRL dataset has changed before fetching full records via sec-edgar/facts-list.
- Evaluating the payload size and total fact counts for an entity before running data extraction jobs.
- Determining the date range of XBRL filings currently available for a given company.
- Verifying which accounting taxonomies and measurement units are present in a company's disclosures.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/facts-status" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cik": "320193"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cik` | string | Yes | SEC Central Index Key, with or without leading zeros. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cik": "0000320193",
  "concept_count": 520,
  "content_hash": "f085735b4d08fb116ade18d24247ffabe11df8eb52eae6556b165831f15ef1ad",
  "earliest_filed": "2009-07-22",
  "entity_name": "Apple Inc.",
  "file_url": "https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json",
  "frame_fact_count": 10025,
  "hash_source": "sha256_of_body",
  "latest_filed": "2026-11-06",
  "observed_at_ms": 1797128952557,
  "publication_id": "f085735b4d08fb116ade18d24247ffabe11df8eb52eae6556b165831f15ef1ad",
  "published_at": null,
  "record_count": 25604,
  "size_bytes": 3859564,
  "source_url": "https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json",
  "taxonomies": [
    {
      "concept_count": 2,
      "fact_count": 91,
      "taxonomy": "dei"
    }
  ],
  "units": [
    {
      "fact_count": 6,
      "unit": "Store"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cik` | The ten-digit zero-padded Central Index Key assigned to the entity by the SEC. |
| `publication_id` | The SHA-256 digest of the company facts document body, acting as a unique version identifier. |
| `record_count` | Total count of individual XBRL facts present in the entity's facts document. |
| `concept_count` | Number of unique XBRL concepts reported by the entity across all filings. |
| `size_bytes` | Raw size of the filer's facts JSON payload measured in bytes. |
| `earliest_filed` | Date of the earliest SEC filing included in the dataset, formatted as YYYY-MM-DD. |
| `latest_filed` | Date of the most recent SEC filing included in the dataset, formatted as YYYY-MM-DD. |
| `taxonomies[].taxonomy` | Identifier of the XBRL taxonomy schema, such as 'us-gaap', 'dei', or 'ffd'. |
| `taxonomies[].fact_count` | Number of facts associated with the specified taxonomy. |
| `units[].unit` | Measurement unit applied to the facts, such as 'USD', 'shares', or custom unit designations. |

### Notes

- The input `cik` parameter accepts Central Index Key strings either with or without leading zeros.
- Because the source data does not supply HTTP ETag or Last-Modified headers, `publication_id` and `content_hash` are generated from the SHA-256 hash of the response body.
- To retrieve individual fact records after checking document status, query [sec-edgar/facts-list](/apis/sec-edgar/facts-list).
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/facts-status.json`](../../../catalog/models/sec-edgar/facts-status.json) · Store page: https://www.sandbase.ai/model/sec-edgar/facts-status
