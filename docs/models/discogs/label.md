# Discogs Label API: pricing, parameters and code examples

`discogs/label` · data API · Discogs · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

One Discogs label by label ID: name, profile, contact info, parent label, sublabels, external URLs and images.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "discogs/label", "label_id": "1"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('discogs/label', {'label_id': '1'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("discogs/label", {
  "label_id": "1"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "discogs/label", sandbase.Params{
	"label_id": "1",
})
```

Same call via the path form: `POST /v1/api/discogs/label` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `label_id` | string | yes | Discogs label ID from search or a release's labels list, or from a discogs.com/label/<id> URL.  |

## Details

One Discogs label by label ID: name, profile, contact info, parent label, sublabels, external URLs and images.

### When to use

One Discogs label by label ID: name, profile, contact info, parent label, sublabels, external URLs and images.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/discogs/label" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"label_id": "1"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `label_id` | string | Yes | Discogs label ID from search or a release's labels list, or from a discogs.com/label/<id> URL. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "contact_info": "Planet E Communications\nP.O. Box 27218\nDetroit, Michigan, MI 48227\nUSA\n\nPhone: +1 313 874 8729\nFax: +1 313 874 8732\nEmail: info@Planet-e.net",
  "data_quality": "Needs Vote",
  "id": 1,
  "images": [
    {
      "height": 24,
      "thumbnail_url": "https://i.discogs.com/lR5oPW3DP1JBpa3GcanKkdU-4qfvflAxvXFyB3k1kiA/rs:fit/g:sm/q:40/h:300/w:300/czM6Ly9kaXNjb2dz/LWRhdGFiYXNlLWlt/YWdlcy9MLTEtMTEx/MTA1Mzg2NS5...",
      "type": "primary",
      "url": "https://i.discogs.com/51Fep2wRb9DP599gYx1U0bO68pvLELvmT4pDaRAa1rQ/rs:fit/g:sm/q:90/h:24/w:132/czM6Ly9kaXNjb2dz/LWRhdGFiYXNlLWlt/YWdlcy9MLTEtMTEx/MTA1Mzg2NS5w...",
      "width": 132
    }
  ],
  "name": "Planet E",
  "observed_at_ms": 1796222400000,
  "parent_label": null,
  "profile": "Carl Craig's classic techno label founded in 1991.\n\nOn at least 1 release, Planet E is listed as publisher.",
  "releases_url": null,
  "resource_url": null,
  "source_url": "https://www.discogs.com/label/1",
  "sublabels": [
    {
      "id": 86537,
      "name": "Antidote (4)",
      "resource_url": null
    }
  ],
  "url": "https://www.discogs.com/label/1-Planet-E",
  "urls": [
    "http://planet-e.net"
  ]
}
```

### Notes

- Data comes from Discogs through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/discogs/label.json`](../../../catalog/models/discogs/label.json) · Store page: https://www.sandbase.ai/model/discogs/label
