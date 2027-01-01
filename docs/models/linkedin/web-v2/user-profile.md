# LinkedIn User Profile API (linkedin/web-v2/user-profile): pricing, parameters and code examples

`linkedin/web-v2/user-profile` · data API · LinkedIn · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/linkedin.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=linkedin%2Fweb-v2%2Fuser-profile#inspect)

**Price:** $0.008 per call · **Modes:** sync

Retrieves public profile details for a LinkedIn member. Input the full profile link to look up member information.

## Pricing

- **$0.008 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=linkedin%2Fweb-v2%2Fuser-profile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=linkedin%2Fweb-v2%2Fuser-profile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "linkedin/web-v2/user-profile", "url": "https://www.linkedin.com/posts/...-activity-...-xxxx"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('linkedin/web-v2/user-profile', {'url': 'https://www.linkedin.com/posts/...-activity-...-xxxx'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("linkedin/web-v2/user-profile", {
  "url": "https://www.linkedin.com/posts/...-activity-...-xxxx"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "linkedin/web-v2/user-profile", sandbase.Params{
		"url": "https://www.linkedin.com/posts/...-activity-...-xxxx",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/linkedin/web-v2/user-profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Full profile URL (e.g. https://www.linkedin.com/in/williamhgates/).  |

## Details

Retrieve public LinkedIn member profile information using a valid member link. Provide the target link using the `url` parameter.

### Use cases

- Look up public professional background details using a member profile link.
- Enrich internal contact records with public LinkedIn profile data.
- Verify professional profiles via their canonical profile link.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/linkedin/web-v2/user-profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.linkedin.com/posts/...-activity-...-xxxx"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Full profile URL (e.g. https://www.linkedin.com/in/williamhgates/). |

### Notes

- Pass a complete profile link to the `url` parameter, such as https://www.linkedin.com/in/williamhgates/.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [LinkedIn Company Posts](company-posts.md): Returns posts from a LinkedIn organization page using the company URL.
- [LinkedIn Company Profile](company-profile.md): Returns LinkedIn company profile details, including affiliated organizations, using a direct company page URL.
- [LinkedIn Job Details](job-detail.md): Returns detailed information for a specific LinkedIn job posting via its URL.

---
Machine-readable: [`catalog/models/linkedin/web-v2/user-profile.json`](../../../../catalog/models/linkedin/web-v2/user-profile.json) · Store page: https://www.sandbase.ai/model/linkedin/web-v2/user-profile
