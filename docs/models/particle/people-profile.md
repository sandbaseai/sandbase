# Particle People Profile API: pricing, parameters and code examples

`particle/people-profile` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use to go from a name on an episode to the person: who they are, where they work and worked, and their profile links.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/people-profile", "id": "ryan-day"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/people-profile', {'id': 'ryan-day'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/people-profile", {
  "id": "ryan-day"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/people-profile", sandbase.Params{
	"id": "ryan-day",
})
```

Same call via the path form: `POST /v1/api/particle/people-profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id.  |

## Details

The Particle People Profile API returns biographical, career, and identity data for a single person, including summaries, knowledge-graph references, and social profile links. Requests require an identifier parameter passed as a person slug, a knowledge-graph slug, or an encoded person ID.

### Use cases

- Displaying full biographical information and titles for guests or hosts mentioned in podcast episodes.
- Connecting users to verified social media profiles on platforms like LinkedIn, Instagram, and X.
- Mapping public figures to canonical Wikipedia pages and external knowledge-graph identifiers.
- Retrieving organizational and role history, such as coaching and athletic tenures for sports figures.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/people-profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "ryan-day"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "description": "Head football coach at Ohio State University (since 2019), led the Buckeyes to the 2024 national championship.",
  "detailed_description": "Ryan Patrick Day is an American football coach and former college football player. He is the 24th and current head football coach at Ohio State University, a...",
  "external_links": [
    {
      "identifier": "day.ryan",
      "platform": {
        "display_name": "Instagram",
        "name": "instagram",
        "type": "social_profile"
      },
      "url": "https://www.instagram.com/day.ryan/"
    }
  ],
  "id": "6f4FefbjfX4Nll78K0yAMB",
  "knowledge_graph_entity": {
    "id": "4cdLogADQpwycpL",
    "slug": "ryan-day",
    "wikipedia_url": "https://en.wikipedia.org/wiki/Ryan_Day"
  },
  "name": "Ryan Day",
  "slug": "ryan-day",
  "sports": {
    "sports": [
      "American football"
    ],
    "teams": [
      {
        "entity_slug": "ohio-state-buckeyes-football",
        "leagues": [
          "Big Ten Conference"
        ],
        "name": "Ohio State Buckeyes football",
        "role": "coach",
        "start_year": 2019
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | The unique internal identifier for the person record. |
| `name` | The person's full display name. |
| `slug` | The URL-friendly identifier for the person. |
| `description` | A brief summary of the person's primary role and notable achievements. |
| `detailed_description` | An extended biographical narrative detailing the person's background and career history. |
| `external_links[].platform.name` | The machine-readable name of the external service or social platform, such as 'instagram' or 'linkedin'. |
| `external_links[].url` | The direct web URL to the person's external profile or page. |
| `knowledge_graph_entity.wikipedia_url` | The URL to the person's corresponding Wikipedia article, if mapped in the knowledge graph. |
| `sports.teams[].name` | The display name of an associated sports team or athletic organization. |
| `sports.teams[].role` | The role held at the affiliated sports team, such as 'coach' or 'athlete'. |

### Notes

- The required `id` parameter accepts a person slug, an internal encoded ID, or a knowledge-graph entity slug.
- Specific domain blocks like `sports` are populated only when relevant to the individual's career history.
- This endpoint returns profile details only; to view podcast appearance history and guest records, use [particle/people-guest](/apis/particle/people-guest).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/people-profile.json`](../../../catalog/models/particle/people-profile.json) · Store page: https://www.sandbase.ai/model/particle/people-profile
