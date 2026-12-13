# Ballotpedia Statewide Races API: pricing, parameters and code examples

`ballotpedia/statewide-races` · data API · Ballotpedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Questions like 'who is running for governor of New Hampshire', 'who is the Democratic nominee for NH governor', 'which candidates are on the 2026 U.S.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ballotpedia/statewide-races", "state": "WI"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ballotpedia/statewide-races', {'state': 'WI'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ballotpedia/statewide-races", {
  "state": "WI"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ballotpedia/statewide-races", sandbase.Params{
	"state": "WI",
})
```

Same call via the path form: `POST /v1/api/ballotpedia/statewide-races` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `state` | string | yes | Two-letter US state or DC postal code, e.g. NH for New Hampshire. Pattern: ^[A-Za-z]{2}$.  |
| `election` | string |  | Election date, YYYY-MM-DD, e.g. 2026-11-03 (general) or a primary date. Omit for the next upcoming election in the state. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |

## Details

Statewide races and candidates for a US state by two-letter code, no address needed: governor, U.S. Senate, lieutenant governor, attorney general, secretary of state and other statewide offices, plus statewide ballot measures, for one election date (default: the next upcoming election). Each race lists its candidates with party, incumbency and ballot status and links to Ballotpedia's election article, e.g. the 2026 New Hampshire gubernatorial election (Democratic nominee, Republican incumbent, Libertarian). Elections since 2022 work. Returns not_found when Ballotpedia lists no statewide race or measure in the state on that date.

### When to use

Questions like 'who is running for governor of New Hampshire', 'who is the Democratic nominee for NH governor', 'which candidates are on the 2026 U.S. Senate ballot in Maine'. Candidate ids feed candidate_details (background, prior offices, endorsements, campaign website); ballot measure ids feed ballot_measure_details. For district, county and local races use geocode_address then ballot_for_date.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ballotpedia/statewide-races" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"state": "WI"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `election` | string | No | Election date, YYYY-MM-DD, e.g. 2026-11-03 (general) or a primary date. Omit for the next upcoming election in the state. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `state` | string | Yes | Two-letter US state or DC postal code, e.g. NH for New Hampshire. Pattern: ^[A-Za-z]{2}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ballot_measure_count": 1,
  "candidate_count": 6,
  "candidate_lists_complete": true,
  "district_count": 1,
  "districts": [
    {
      "ballot_measures": [
        {
          "district_type": "State",
          "id": 29252,
          "name": "New Hampshire Eliminate Office of Register of Probate Amendment (2026)"
        }
      ],
      "id": 541,
      "name": "New Hampshire",
      "precise_boundary": true,
      "races": [
        {
          "candidates": [
            {
              "id": 347484,
              "image_url": "https://ballotpedia-api4.s3.amazonaws.com/files/CHRIS_PAPPAS.jpg",
              "is_incumbent": false,
              "is_write_in": false,
              "name": "Chris Pappas",
              "parties": [
                {
                  "id": 2,
                  "name": "Democratic Party",
                  "url": "https://ballotpedia.org/Democratic_Party"
                }
              ],
              "person_id": 95287,
              "running_mate": null,
              "status": "On the Ballot",
              "survey_exists": false,
              "url": "https://ballotpedia.org/Chris_Pappas",
              "withdrew_still_on_ballot": false
            }
          ],
          "id": 62972,
          "number_of_seats": 1,
          "office": {
            "branch": "Legislative",
            "chamber": "Upper",
            "id": 3526,
            "is_partisan": "Partisan all",
            "level": "Federal",
            "name": "U.S. Senate New Hampshire",
            "type": "Senator",
            "url": "https://ballotpedia.org/List_of_United_States_Senators_from_New_Hampshire"
          },
          "office_position": null,
          "race_type": "Regular",
          "stage_type": "General",
          "url": "https://ballotpedia.org/United_States_Senate_election_in_New_Hampshire,_2026"
        }
      ],
      "type": "State"
    }
  ],
  "election_date": "2026-11-03",
  "lat": 43.2067,
  "long": -71.5381,
  "observed_at_ms": 1793746791875,
  "polling_place_locator_url": "https://app.sos.nh.gov/pollingplacesampleballot",
  "race_count": 2,
  "source_url": "https://api4.ballotpedia.org/test",
  "state": {
    "abbreviation": "NH",
    "id": 541,
    "name": "New Hampshire"
  },
  "state_code": "NH"
}
```

### Notes

- Data comes from Ballotpedia through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ballotpedia/statewide-races.json`](../../../catalog/models/ballotpedia/statewide-races.json) · Store page: https://www.sandbase.ai/model/ballotpedia/statewide-races
