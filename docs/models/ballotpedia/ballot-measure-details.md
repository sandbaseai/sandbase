# Ballotpedia Ballot Measure Details API: pricing, parameters and code examples

`ballotpedia/ballot-measure-details` · data API · Ballotpedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

After ballot_for_date or districts_for_coordinate, with a ballot measure id.

## Pricing

- **$0.01 per call** (USD)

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

One ballot measure by Ballotpedia id: title, article URL, ballot question, yes/no vote summaries, arguments for and against with authors and sources, and the committee, donor and social-link sections as returned.

### When to use

After ballot_for_date or districts_for_coordinate, with a ballot measure id.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "arguments_against": [
    {
      "argument": "\"None of us want to be in a position to prevent large, meaningful gatherings of our neighbors from taking place, and thanks to virtual meeting technology, we...",
      "author": "State Sen. Chris Larson (D-07)",
      "source": "https://urbanmilwaukee.com/pressrelease/republican-backed-constitutional-amendments-take-us-backwards-deny-hard-truths/"
    }
  ],
  "arguments_in_support": [
    {
      "argument": "\"Sadly, in 2020, we saw the government use emergency powers to abridge the people's right to assemble in places of worship. Religious liberty is not granted ...",
      "author": "Daniel Degner, President of Wisconsin Family Action",
      "source": "https://wifamilyaction.org/religious-freedom-constitutional-amendment-on-the-ballot/"
    }
  ],
  "ballot_measure_id": 28844,
  "ballot_question": "<p>Question 1: “Freedom to gather in places of worship during an emergency.&nbsp;</p><p>Shall section 18 of article I of the constitution, which deals with r...",
  "name": "Wisconsin Prohibit Government Closure of Places of Worship During Emergencies Amendment (2026)",
  "no_summary": "<p>A <span style=\"font-weight: 700;\">\"no\"</span>&nbsp;vote <u>opposes</u>&nbsp;this amendment to prohibit the state or any political subdivision from orderin...",
  "observed_at_ms": 1790230430207,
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
  "source_url": "https://api4.ballotpedia.org/myvote_ballot_measures?ballot_measure=28844",
  "url": "https://ballotpedia.org/Wisconsin_Prohibit_Government_Closure_of_Places_of_Worship_During_Emergencies_Amendment_(2026)",
  "yes_summary": "<p>A <strong>\"yes\"</strong>&nbsp;vote <u>supports</u>&nbsp;this amendment to prohibit the state or any political subdivision from ordering the closure of or ..."
}
```

### Notes

- Data comes from Ballotpedia through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ballotpedia/ballot-measure-details.json`](../../../catalog/models/ballotpedia/ballot-measure-details.json) · Store page: https://www.sandbase.ai/model/ballotpedia/ballot-measure-details
