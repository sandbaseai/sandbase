# Particle Advertising Publisher Sponsors API: pricing, parameters and code examples

`particle/advertising-publisher-sponsors` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for who buys a network, and which of them buy it as a bundle: sort by podcast_coverage with a minimum.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-publisher-sponsors", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-publisher-sponsors', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-publisher-sponsors", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-publisher-sponsors", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-publisher-sponsors` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Sponsor name, case-insensitive partial match.  |
| `id` | string | yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher.  |
| `sort` | string |  | ad_count for volume, podcast_coverage for network buyers, episode_reach for breadth.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `min_podcast_coverage` | number |  | Only sponsors on at least this many of the publisher's shows.  |

## Details

Sponsors active across the publisher's catalogue, each with its coverage of that catalogue.

### When to use

Use for who buys a network, and which of them buy it as a bundle: sort by podcast_coverage with a minimum.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-publisher-sponsors" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher. |
| `q` | string | No | Sponsor name, case-insensitive partial match. |
| `sort` | string | No | ad_count for volume, podcast_coverage for network buyers, episode_reach for breadth. |
| `min_podcast_coverage` | number | No | Only sponsors on at least this many of the publisher's shows. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "id": "<id>",
      "name": "<name>",
      "company": {},
      "ad_count": 0,
      "episode_reach": 0,
      "first_seen_at": "<first_seen_at>",
      "last_seen_at": "<last_seen_at>",
      "podcast_coverage": 0,
      "coverage_share": 0
    }
  ]
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-publisher-sponsors.json`](../../../catalog/models/particle/advertising-publisher-sponsors.json) · Store page: https://www.sandbase.ai/model/particle/advertising-publisher-sponsors
