# Ballotpedia Ballot Measure Details API: pricing, parameters and code examples

`ballotpedia/ballot-measure-details` · data API · Ballotpedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After ballot_for_date or districts_for_coordinate, with a ballot measure id.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ballotpedia/ballot-measure-details", "ballot_measure_id": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ballotpedia/ballot-measure-details', {'ballot_measure_id': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ballotpedia/ballot-measure-details", {
  "ballot_measure_id": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ballotpedia/ballot-measure-details", sandbase.Params{
	"ballot_measure_id": 10,
})
```

Same call via the path form: `POST /v1/api/ballotpedia/ballot-measure-details` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `ballot_measure_id` | number | yes | Ballotpedia ballot measure id (ballot_measures[].id from ballot_for_date).  |

## Details

This API returns detailed information about a specific ballot measure, including voting summaries, argument statements, and campaign finance or committee references. It requires a single numeric Ballotpedia ballot measure ID to retrieve the record.

### Use cases

- Displaying plain-language 'yes' and 'no' vote impact summaries inside voter education guides.
- Presenting official support and opposition arguments for upcoming municipal referendums.
- Linking voters to full Ballotpedia reference articles from a custom election portal.
- Auditing committee involvement and donor structures associated with specific state ballot initiatives.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ballotpedia/ballot-measure-details" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ballot_measure_id": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ballot_measure_id` | number | Yes | Ballotpedia ballot measure id (ballot_measures[].id from ballot_for_date). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "arguments_against": [],
  "arguments_in_support": [],
  "ballot_measure_id": 10,
  "ballot_question": null,
  "name": "Alameda, California, Rent Stabilization Ordinance Adoption, Measure L1 (November 2016)",
  "no_summary": "A no vote was a vote against the city's proposed rent control ordinance that would (1) require mediation for any annual rent increases more than 5 percent, (...",
  "observed_at_ms": 1797167734119,
  "overall_summary": null,
  "sections": {
    "committees_opposing": null,
    "committees_supporting": null,
    "socials_links": {
      "oppose": null,
      "support": null
    },
    "top_donors": {
      "oppose": null,
      "support": null
    }
  },
  "source_url": "https://api4.ballotpedia.org/myvote_ballot_measures?ballot_measure=10",
  "url": "https://ballotpedia.org/Alameda,_California,_Rent_Stabilization_Ordinance_Adoption,_Measure_L1_(November_2016)",
  "yes_summary": "A yes vote was a vote in favor of the city's proposed rent control ordinance that would (1) require mediation for any annual rent increases more than 5 perce..."
}
```

### Response fields

| Field | Meaning |
|---|---|
| `ballot_measure_id` | The unique numeric identifier for the ballot measure in Ballotpedia. |
| `name` | The full title of the ballot measure, including jurisdiction and election year. |
| `yes_summary` | A summary describing the policy outcome if voters approve the measure. |
| `no_summary` | A summary describing the policy outcome if voters reject the measure. |
| `url` | The URL to the complete Ballotpedia article covering this ballot measure. |
| `observed_at_ms` | The timestamp indicating when this record was captured, represented as a Unix epoch in milliseconds. |
| `arguments_in_support` | An array of recorded arguments favoring the measure, along with their authors and sources. |
| `arguments_against` | An array of recorded arguments opposing the measure, along with their authors and sources. |
| `sections.top_donors` | An object detailing major financial contributors categorized by support and opposition stances. |

### Notes

- You can discover relevant measure IDs based on location using [ballotpedia/districts-for-coordinate](/apis/ballotpedia/districts-for-coordinate).
- Fields such as ballot_question, overall_summary, and individual committee breakdowns will return null if data has not been cataloged for that measure.
- The ballot_measure_id parameter must be supplied as a number in the request body.
- Data comes from Ballotpedia and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ballotpedia/ballot-measure-details.json`](../../../catalog/models/ballotpedia/ballot-measure-details.json) · Store page: https://www.sandbase.ai/model/ballotpedia/ballot-measure-details
