# FDA Records Warning Letters API: pricing, parameters and code examples

`fda/records-warning-letters` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Find warning letters about a company, product, ingredient or violation type, or recent letters from one FDA center.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/records-warning-letters"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/records-warning-letters', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/records-warning-letters", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/records-warning-letters", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fda/records-warning-letters` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `skip` | number |  | Skip.  |
| `sort` | string |  | Sort.  |
| `year` | number |  | Letter issue year.  |
| `limit` | number |  | Limit.  |
| `query` | string |  | Full-text search over company, subject and letter text, e.g. semaglutide or "SCA Pharmaceuticals" in double quotes for a phrase.  |
| `issuing_office` | string |  | Issuing office words, e.g. Center for Drug Evaluation and Research or CDER.  |
| `issued_within_days` | number |  | Letters issued in the last 7, 30, 60 or 90 days.  |
| `posted_within_days` | number |  | Letters posted on fda.gov in the last 7, 30, 60 or 90 days.  |

## Details

Search FDA warning letters posted on fda.gov: company, letter issue and posted dates, issuing office, subject, links to any posted response or close-out letter, and a matching excerpt. Filter by full-text query (company, subject or letter text), issuing office, issue year, or letters issued or posted in the last 7, 30, 60 or 90 days. The fda.gov listing holds letters posted since January 2021; older letters are in FDA's archive and not searched.

### When to use

Find warning letters about a company, product, ingredient or violation type, or recent letters from one FDA center. Read a letter's full text with warning_letter.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/records-warning-letters" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `issued_within_days` | number | No | Letters issued in the last 7, 30, 60 or 90 days. |
| `issuing_office` | string | No | Issuing office words, e.g. Center for Drug Evaluation and Research or CDER. |
| `limit` | number | No | Limit. |
| `posted_within_days` | number | No | Letters posted on fda.gov in the last 7, 30, 60 or 90 days. |
| `query` | string | No | Full-text search over company, subject and letter text, e.g. semaglutide or "SCA Pharmaceuticals" in double quotes for a phrase. |
| `skip` | number | No | Skip. |
| `sort` | string | No | Sort. |
| `year` | number | No | Letter issue year. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "letters": [
    {
      "closeout_letter": null,
      "company_name": "SCA Pharmaceuticals, LLC",
      "excerpt": "… SCA Pharmaceuticals, LLC … WARNING LETTER WL # 724202 September … 30, 2025, an FDA investigator inspected your facility, SCA Pharmaceuticals, LLC located a...",
      "issuing_office": "Center for Drug Evaluation and Research (CDER)",
      "letter_id": "sca-pharmaceuticals-llc-724202-09142026",
      "letter_issue_date": "2026-09-14",
      "posted_date": "2026-10-13",
      "response_letter": null,
      "subject": "CGMP/Finished Pharmaceuticals/Adulterated",
      "url": "https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/sca-pharmaceuticals-llc-724202-09142026"
    }
  ],
  "next_skip": null,
  "observed_at_ms": 1792445847163,
  "pagination_truncated": false,
  "skip": 0,
  "source_url": "https://www.fda.gov/datatables/views/ajax?_drupal_ajax=1&_wrapper_format=drupal_ajax&pager_element=0&view_args=&view_base_path=inspections-compliance-enforce...",
  "total_matching": 1
}
```

### Notes

- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-warning-letters.json`](../../../catalog/models/fda/records-warning-letters.json) · Store page: https://www.sandbase.ai/model/fda/records-warning-letters
