# National Diet Library of Japan ISBN Metadata API: pricing, parameters and code examples

`ndl-go-jp/lookup-isbn` · data API · National Diet Library of Japan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/national-diet-library-of-japan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ndl-go-jp%2Flookup-isbn#inspect)

**Price:** variable (reference: $0.001) · **Modes:** sync

Retrieving authoritative Japanese bibliographic metadata (title, katakana reading, authors, publisher, NDL Bib ID, JPNO, subjects, and holding library links) for a known ISBN.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ndl-go-jp%2Flookup-isbn#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ndl-go-jp%2Flookup-isbn#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ndl-go-jp/lookup-isbn", "isbn": "410209704X"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ndl-go-jp/lookup-isbn', {'isbn': '410209704X'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ndl-go-jp/lookup-isbn", {
  "isbn": "410209704X"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "ndl-go-jp/lookup-isbn", sandbase.Params{
		"isbn": "410209704X",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ndl-go-jp/lookup-isbn` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `isbn` | string | yes | ISBN-10 or ISBN-13 (hyphens optional, e.g. 9784297105082).  |

## Details

Look up a single bibliographic record in the National Diet Library of Japan catalog by ISBN-10 or ISBN-13.

### When to use

Retrieving authoritative Japanese bibliographic metadata (title, katakana reading, authors, publisher, NDL Bib ID, JPNO, subjects, and holding library links) for a known ISBN.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ndl-go-jp/lookup-isbn" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"isbn": "9784297105082"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `isbn` | string | Yes | ISBN-10 or ISBN-13 (hyphens optional, e.g. 9784297105082). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "authors": [
    "有賀, 友紀"
  ],
  "categories": [
    "図書"
  ],
  "descriptions": [
    "RStudio & Jupyter Notebook対応"
  ],
  "extent": "416p",
  "id": "R100000002-I029574695",
  "isbn": "978-4-297-10508-2",
  "issued_date": "2019.4",
  "jpno": "23204934",
  "ndl_bib_id": "029574695",
  "price": "2980円",
  "publisher": "技術評論社",
  "see_also": [
    "https://www.lib.pref.ibaraki.jp/licsxp-kopac/WOpacMsgNewListToTifTilDetailAction.do?tilcod=1003000429000"
  ],
  "source_url": "https://ndlsearch.ndl.go.jp/api/opensearch?isbn=9784297105082",
  "subjects": [
    "数理統計学--データ処理"
  ],
  "title": "RとPythonで学ぶ実践的データサイエンス&機械学習",
  "title_transcription": "アール ト パイソン デ マナブ ジッセンテキ データ サイエンス アンド キカイ ガクシュウ",
  "url": "https://ndlsearch.ndl.go.jp/books/R100000002-I029574695"
}
```

### Notes

- Data comes from National Diet Library of Japan and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ndl-go-jp/lookup-isbn.json`](../../../catalog/models/ndl-go-jp/lookup-isbn.json) · Store page: https://www.sandbase.ai/model/ndl-go-jp/lookup-isbn
