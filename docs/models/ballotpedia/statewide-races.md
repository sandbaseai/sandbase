# Ballotpedia Statewide Races API: pricing, parameters and code examples

`ballotpedia/statewide-races` · data API · Ballotpedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Questions like 'who is running for governor of New Hampshire', 'who is the Democratic nominee for NH governor', 'which candidates are on the 2026 U.S.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Returns statewide election races, candidates, and ballot measures for a specific US state without requiring a street address. It accepts a two-letter state postal code and an optional election date formatted as YYYY-MM-DD. When no date is provided, the API defaults to the state's next upcoming election.

### Use cases

- Identify declared candidates and incumbents running for governor or statewide judicial seats.
- Retrieve the slate of statewide ballot measures scheduled for an upcoming state election.
- Verify whether candidate lists for a statewide race are finalized or still being updated.
- Collect candidate identifiers to query deeper profile, endorsement, and campaign website data.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ballot_measure_count": 0,
  "candidate_count": 2,
  "candidate_lists_complete": false,
  "district_count": 1,
  "districts": [
    {
      "ballot_measures": [],
      "id": 562,
      "name": "Wisconsin",
      "precise_boundary": true,
      "races": [
        {
          "candidates": [
            {
              "id": 441271,
              "image_url": "https://ballotpedia-api4.s3.amazonaws.com/files/Colon_Pedro.jpg",
              "is_incumbent": false,
              "is_write_in": false,
              "name": "Pedro A. Colón",
              "parties": [
                {
                  "id": 7,
                  "name": "Nonpartisan",
                  "url": "https://ballotpedia.org/Nonpartisan"
                }
              ],
              "person_id": 84887,
              "running_mate": null,
              "status": "Candidacy Declared",
              "survey_exists": false,
              "url": "https://ballotpedia.org/Pedro_Colón",
              "withdrew_still_on_ballot": false
            }
          ],
          "id": 90746,
          "number_of_seats": 1,
          "office": {
            "branch": "Judicial",
            "chamber": null,
            "id": 10347,
            "is_partisan": "Nonpartisan all",
            "level": "State",
            "name": "Wisconsin Supreme Court",
            "type": "Judge of court of last resort",
            "url": "https://ballotpedia.org/Wisconsin_Supreme_Court"
          },
          "office_position": "Annette Ziegler's seat",
          "race_type": "Regular",
          "stage_type": "Primary",
          "url": "https://ballotpedia.org/Wisconsin_Supreme_Court_elections,_2027"
        }
      ],
      "type": "State"
    }
  ],
  "election_date": "2027-02-16",
  "lat": 43.0747,
  "long": -89.3842,
  "observed_at_ms": 1797167735651,
  "polling_place_locator_url": "https://myvote.wi.gov/en-us/Find-My-Polling-Place",
  "race_count": 1,
  "source_url": "https://api4.ballotpedia.org/sample_ballot/get_ballot_by_date",
  "state": {
    "abbreviation": "WI",
    "id": 562,
    "name": "Wisconsin"
  },
  "state_code": "WI"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `election_date` | The date of the election represented in YYYY-MM-DD format. |
| `candidate_lists_complete` | Boolean flag indicating whether the candidate filing and qualification lists are finalized for the election. |
| `districts[].races[].office.name` | The official title of the statewide office up for election, such as a state supreme court or governorship. |
| `districts[].races[].stage_type` | The election stage, such as 'Primary' or 'General'. |
| `districts[].races[].candidates[].id` | Unique integer identifier for the candidate's entry in this specific race. |
| `districts[].races[].candidates[].is_incumbent` | Boolean flag indicating whether the candidate currently holds the office. |
| `districts[].races[].candidates[].parties[].name` | The political party affiliation declared by the candidate, such as 'Nonpartisan' or a recognized party name. |
| `polling_place_locator_url` | URL to the state's official polling place locator website. |

### Notes

- Historical data covers elections back to 2022; the API returns 'not_found' if no statewide races or measures exist on the queried date.
- For district-level, county, or municipal races not covered by statewide queries, use [ballotpedia/geocode-address](/apis/ballotpedia/geocode-address) to resolve the voter's location first.
- Identifiers returned in `districts[].ballot_measures` can be passed to [ballotpedia/ballot-measure-details](/apis/ballotpedia/ballot-measure-details) to retrieve full ballot summaries and text.
- Data comes from Ballotpedia and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ballotpedia/statewide-races.json`](../../../catalog/models/ballotpedia/statewide-races.json) · Store page: https://www.sandbase.ai/model/ballotpedia/statewide-races
