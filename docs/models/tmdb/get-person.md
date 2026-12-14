# TMDB Get Person API: pricing, parameters and code examples

`tmdb/get-person` · data API · TMDB · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Who someone is and what they have been in or worked on.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tmdb/get-person"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tmdb/get-person', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tmdb/get-person", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tmdb/get-person", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/tmdb/get-person` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A themoviedb.org person URL; alternative to person_id.  |
| `person_id` | number |  | TMDB person id.  |

## Details

One person from their TMDB page: name, biography, known-for department, known credits count, gender, birthday and deathday, place of birth, also-known-as names, profile image, the known-for titles and the full filmography grouped by department with year, title, media type, character or job and TV episode count.

### When to use

Who someone is and what they have been in or worked on.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tmdb/get-person" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `person_id` | number | No | TMDB person id. |
| `url` | string | No | A themoviedb.org person URL; alternative to person_id. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "also_known_as": [
    "Florence Rose C. M. Pugh"
  ],
  "biography": "Florence Pugh (born 3 January 1996) is an English actress. Her accolades include a British Independent Film Award, in addition to nominations for an Academy ...",
  "birthday": "1996-01-03",
  "credits": [
    {
      "department": "Acting",
      "episode_count": null,
      "media_type": "movie",
      "role": "Cassandra / Judith",
      "title": "Cassandra at the Wedding",
      "tmdb_id": 1024778,
      "url": "https://www.themoviedb.org/movie/1024778-cassandra-at-the-wedding",
      "year": null
    }
  ],
  "deathday": null,
  "gender": "Female",
  "homepage": null,
  "known_credits": 62,
  "known_for": [
    {
      "media_type": "movie",
      "title": "Midsommar",
      "tmdb_id": 530385,
      "url": "https://www.themoviedb.org/movie/530385-midsommar"
    }
  ],
  "known_for_department": "Acting",
  "name": "Florence Pugh",
  "observed_at_ms": 1791923494514,
  "person_id": 1373737,
  "place_of_birth": "Oxford, Oxfordshire, England UK",
  "profile_url": "https://image.tmdb.org/t/p/w500/2URrZb95t3kY6pLroKny3Enmabp.jpg",
  "url": "https://www.themoviedb.org/person/1373737-florence-pugh"
}
```

### Notes

- Data comes from TMDB and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tmdb/get-person.json`](../../../catalog/models/tmdb/get-person.json) · Store page: https://www.sandbase.ai/model/tmdb/get-person
