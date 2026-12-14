# Wikipedia Wikidata Property API: pricing, parameters and code examples

`wikipedia/wikidata-property` · data API · Wikipedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Read a Wikidata property by PID: its labels, descriptions, datatype and statements.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wikipedia/wikidata-property", "identifier": "P31"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wikipedia/wikidata-property', {'identifier': 'P31'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("wikipedia/wikidata-property", {
  "identifier": "P31"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "wikipedia/wikidata-property", sandbase.Params{
	"identifier": "P31",
})
```

Same call via the path form: `POST /v1/api/wikipedia/wikidata-property` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `fields` | array |  | Return only these fields, in dot notation, for example `entity.labels.en` or `entity.statements.P569`. Omit for the full record.  |
| `identifier` | string | yes | Wikidata property ID (PID), for example `P31` (instance of) or `P569` (date of birth).  |

## Details

This API retrieves the latest revision of a single Wikidata property record by its identifier. Requests require a property ID (PID) such as P31 and optionally accept a list of specific field paths to filter the returned payload.

### Use cases

- Resolve property IDs found in Wikidata entity statements into human-readable definitions.
- Retrieve localized alias collections to support multilingual search and entity linking.
- Track the latest modification timestamps for property schema definitions.
- Inspect property metadata before constructing or validating SPARQL queries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wikipedia/wikidata-property" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"identifier": "P31"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `identifier` | string | Yes | Wikidata property ID (PID), for example `P31` (instance of) or `P569` (date of birth). |
| `fields` | array<string> | No | Return only these fields, in dot notation, for example `entity.labels.en` or `entity.statements.P569`. Omit for the full record. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "date_modified": "2026-12-12T22:38:46Z",
  "date_previously_modified": "2026-12-06T13:32:15Z",
  "entity": {
    "aliases": {
      "am": [
        "አይነት"
      ],
      "ar": [
        "فرد مميز من"
      ],
      "ary": [
        "نمودج ديال"
      ],
      "as": [
        "উদাহৰণ"
      ],
      "ast": [
        "ye un"
      ],
      "az": [
        "nümunəsidir"
      ],
      "ban": [
        "wantah"
      ],
      "bar": [
        "is a Instanz vo"
      ],
      "be": [
        "гэта асобны выпадак паняцця"
      ],
      "be-tarask": [
        "выключны выпадак панятку"
      ],
      "bg": [
        "e"
      ],
      "bho": [
        "जेकर उदाहरण हवे"
      ]
    },
    "descriptions": {
      "ar": "يُعتبر هذا الموضوع مثالًا وعضوًا خاصا في ذلك الصنف؛ يختلف عن P279 (صنف فرعي من)؛ على سبيل المثال: إيفرست هو نموذج لجبل؛ أما البركان فهو صنف فرعي من الجبل (وك...",
      "ast": "esti elementu ye un casu concretu d'esta categoría o grupu",
      "az": "bu element müəyyən anlayışın xüsusi halını təsvir edir. P279 (yarımsinif) ilə səhv salmayın.",
      "be": "агульнае значэнне, чым з’яўляецца аб’ект",
      "be-tarask": "агульнае азначэньне, чым зьяўляецца аб’ект",
      "bg": "обектът представлява екземпляр (конкретен обект) от даден клас",
      "bho": "अइसन वर्ग (क्लास) जेकर ई बिसय सटीक उदाहरण आ सदस्य बा; P279 (सबक्लास) से अलग: के2 परबत के उदाहरण हवे; ज्वालामुखी परबत के सबक्लास हवे (आ जवालामुखी थलरूप सभ के ...",
      "bn": "যে শ্রেণীর অন্তর্ভুক্ত",
      "bo": "མཚན་གཞི་གང་ཞིག་གི་རིགས་སུ་གཏོགས་པ། ནང་གསེས་དང་མི་འདྲ། དཔེར་ན་ཇོ་མོ་གླང་མ་ནི་རིའི་རིགས་སུ་གཏོགས་ཡིན་ལ་མེ་རི་ནི་རིའི་ནང་གསེས་ཤིག་རེད།",
      "br": "bez' ez eo an elfenn-mañ un draezenn fetis eus ar c'hevrennad, rummad pe strollad traezoù-mañ",
      "ca": "aquest element és un objecte concret (instància) d'aquesta classe, categoria o grup d'objectes",
      "cs": "tato položka je jedna konkrétní věc (exemplář, případ, příklad) patřící do uvedené třídy, kategorie nebo typu předmětů"
    },
    "identifier": "P31",
    "labels": {
      "acm": "نوع من",
      "af": "is 'n",
      "aig": "a wan",
      "am": "አይነተ አባል",
      "ami": "oriraan",
      "an": "instancia de",
      "ar": "نموذج من",
      "ary": "موضيل ديال",
      "arz": "واحد من",
      "as": "নিদৰ্শন",
      "ast": "instancia de",
      "av": "инстанциялъун жиб кколеб"
    },
    "statements": {
      "P10787": [
        "..."
      ],
      "P11914": [
        "..."
      ],
      "P1628": [
        "..."
      ],
      "P1629": [
        "..."
      ],
      "P1659": [
        "..."
      ],
      "P1855": [
        "..."
      ],
      "P1896": [
        "..."
      ],
      "P2302": [
        "..."
      ],
      "P2559": [
        "..."
      ],
      "P2668": [
        "..."
      ],
      "P2875": [
        "..."
      ],
      "P31": [
        "..."
      ]
    },
    "type": "property"
  },
  "event": {
    "date_created": "2026-12-12T22:38:48.480246Z",
    "date_published": "2026-12-12T22:38:48.480246Z",
    "identifier": "adfb393a-a482-44b7-b634-26a394662768",
    "type": "update"
  },
  "identifier": 3918489,
  "is_part_of": {
    "identifier": "wikidatawiki",
    "url": "https://www.wikidata.org"
  },
  "license": [
    {
      "identifier": "CC-BY-SA-4.0",
      "name": "Creative Commons Attribution-ShareAlike License 4.0",
      "url": "https://creativecommons.org/licenses/by-sa/4.0/"
    }
  ],
  "name": "P31",
  "namespace": {
    "identifier": 120
  },
  "previous_version": {
    "identifier": 2578581500,
    "namespace": {
      "identifier": 0
    }
  },
  "url": "https://www.wikidata.org/wiki/Property:P31",
  "version": {
    "comment": "/* wbsetclaim-create:2||1 */ [[Property:P2302]]: [[Q52558054]]",
    "editor": {
      "date_started": "2021-05-01T19:18:06Z",
      "edit_count": 833149,
      "groups": [
        "*"
      ],
      "identifier": 5050751,
      "name": "عُثمان"
    },
    "identifier": 2581763075
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `date_modified` | ISO 8601 UTC timestamp showing when this property was most recently edited. |
| `date_previously_modified` | ISO 8601 UTC timestamp of the revision prior to the latest modification. |
| `entity` | Top-level container holding the property's metadata, labels, and statements. |
| `entity.aliases` | Key-value mapping of language codes to arrays of alternate labels and synonyms. |
| `entity.aliases.en[]` | Alternative names and search phrases for the property in English. |
| `entity.aliases.de[]` | Alternative names and search phrases for the property in German. |

### Notes

- The identifier parameter must be formatted as a standard Wikidata property ID, consisting of an uppercase 'P' followed by numbers (such as P31).
- Pass dot-notation paths in the fields array, such as entity.labels.en, to return only specific subsections of the record.
- To look up full entity records rather than property definitions, use [wikipedia/wikidata-item](/apis/wikipedia/wikidata-item).
- Data comes from Wikipedia and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wikipedia/wikidata-property.json`](../../../catalog/models/wikipedia/wikidata-property.json) · Store page: https://www.sandbase.ai/model/wikipedia/wikidata-property
