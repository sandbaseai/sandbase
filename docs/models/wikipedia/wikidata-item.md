# Wikipedia Wikidata Item API: pricing, parameters and code examples

`wikipedia/wikidata-item` · data API · Wikipedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Read a Wikidata item by QID: labels, descriptions and aliases in every language, all statements (property values with qualifiers and references) and links to its article on each wiki.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wikipedia/wikidata-item", "identifier": "Q42"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wikipedia/wikidata-item', {'identifier': 'Q42'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("wikipedia/wikidata-item", {
  "identifier": "Q42"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "wikipedia/wikidata-item", sandbase.Params{
	"identifier": "Q42",
})
```

Same call via the path form: `POST /v1/api/wikipedia/wikidata-item` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `fields` | array |  | Return only these fields, in dot notation, for example `entity.labels.en` or `entity.statements.P569`. Omit for the full record.  |
| `identifier` | string | yes | Wikidata item ID (QID), for example `Q42`. An article's main_entity.identifier is its QID.  |

## Details

This endpoint returns the latest revision of a Wikidata item, including its multilingual aliases, descriptions, labels, and statements. It requires a Wikidata entity QID and supports an optional field filter to restrict which properties are returned.

### Use cases

- Retrieve multilingual aliases and alternative spellings for a known entity.
- Fetch localized entity descriptions across different language editions.
- Read structured statements and relationships linked to a specific entity QID.
- Extract revision timestamps to check when an entity's data was last updated.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wikipedia/wikidata-item" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"identifier": "Q42"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `identifier` | string | Yes | Wikidata item ID (QID), for example `Q42`. An article's main_entity.identifier is its QID. |
| `fields` | array<string> | No | Return only these fields, in dot notation, for example `entity.labels.en` or `entity.statements.P569`. Omit for the full record. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "date_created": "2012-10-29T18:18:48Z",
  "date_modified": "2026-11-27T09:03:47Z",
  "date_previously_modified": "2026-11-26T06:23:41Z",
  "entity": {
    "aliases": {
      "ar": [
        "دوغلاس نويل آدمز"
      ],
      "az": [
        "Duqlas Noel Adams"
      ],
      "be-tarask": [
        "Дуглас Адамс"
      ],
      "bho": [
        "डग्लस अडम्स"
      ],
      "bn": [
        "ডগলাস নোয়েল অ্যাডামস"
      ],
      "el": [
        "Ντάγκλας Νόελ Άνταμς"
      ],
      "eo": [
        "Douglas ADAMS"
      ],
      "he": [
        "דגלס אדמס"
      ],
      "hy": [
        "Ադամս, Դուգլաս"
      ],
      "ja": [
        "ダグラス・アダムス"
      ],
      "ko": [
        "더글라스 애덤스"
      ],
      "la": [
        "Duglassius Noëlus Adams"
      ]
    },
    "descriptions": {
      "af": "Engelse skrywer en humoris (1952–2001)",
      "ar": "كاتب إنجليزي فكاهي",
      "ary": "كاتب نڭليزي ديال لخيال لعلمي و لفكاهة",
      "as": "ইংৰাজী কল্পবিজ্ঞান লেখক তথা কৌতুকবিদ (১৯৫২–২০০১)",
      "ast": "escritor y humorista inglés",
      "az": "ingilis yazıçı",
      "ba": "инглиз яҙыусыһы, драматург һәм сценарист, юмористик фантастик әҫәрҙәр авторы",
      "bar": "a englischer Science-Fiction-Schriftsteller",
      "be": "англійскі пісьменнік",
      "be-tarask": "ангельскі пісьменьнік, гумарыст",
      "bg": "английски писател и хуморист",
      "bho": "अंग्रेजी भाषा के ब्रिटिश लेखक"
    },
    "identifier": "Q42",
    "labels": {
      "ar": "دوغلاس آدمز",
      "ary": "دوڭلاس أدامز",
      "arz": "دوجلاس ادامز",
      "as": "ড’গলাছ এডাম্‌ছ",
      "az": "Duqlas Adams",
      "azb": "داقلاس آدامز",
      "ba": "Дуглас Адамс",
      "be": "Дуглас Адамс",
      "be-tarask": "Дуглас Адамз",
      "bg": "Дъглас Адамс",
      "bho": "डगलस एडम्स",
      "bn": "ডগলাস অ্যাডামস"
    },
    "sitelinks": {
      "abstractwiki": {
        "badges": "...",
        "title": "Q42",
        "url": "https://abstract.wikipedia.org/wiki/Q42"
      },
      "afwiki": {
        "badges": "...",
        "title": "Douglas Adams",
        "url": "https://af.wikipedia.org/wiki/Douglas_Adams"
      },
      "arwiki": {
        "badges": "...",
        "title": "دوغلاس آدمز",
        "url": "https://ar.wikipedia.org/wiki/%D8%AF%D9%88%D8%BA%D9%84%D8%A7%D8%B3_%D8%A2%D8%AF%D9%85%D8%B2"
      },
      "arwikiquote": {
        "badges": "...",
        "title": "دوجلاس آدامز",
        "url": "https://ar.wikiquote.org/wiki/%D8%AF%D9%88%D8%AC%D9%84%D8%A7%D8%B3_%D8%A2%D8%AF%D8%A7%D9%85%D8%B2"
      },
      "arzwiki": {
        "badges": "...",
        "title": "دوجلاس ادامز",
        "url": "https://arz.wikipedia.org/wiki/%D8%AF%D9%88%D8%AC%D9%84%D8%A7%D8%B3_%D8%A7%D8%AF%D8%A7%D9%85%D8%B2"
      },
      "astwiki": {
        "badges": "...",
        "title": "Douglas Adams",
        "url": "https://ast.wikipedia.org/wiki/Douglas_Adams"
      },
      "azbwiki": {
        "badges": "...",
        "title": "داقلاس آدامز",
        "url": "https://azb.wikipedia.org/wiki/%D8%AF%D8%A7%D9%82%D9%84%D8%A7%D8%B3_%D8%A2%D8%AF%D8%A7%D9%85%D8%B2"
      },
      "azwiki": {
        "badges": "...",
        "title": "Duqlas Adams",
        "url": "https://az.wikipedia.org/wiki/Duqlas_Adams"
      },
      "azwikiquote": {
        "badges": "...",
        "title": "Duqlas Noel Adams",
        "url": "https://az.wikiquote.org/wiki/Duqlas_Noel_Adams"
      },
      "barwiki": {
        "badges": "...",
        "title": "Douglas Adams",
        "url": "https://bar.wikipedia.org/wiki/Douglas_Adams"
      },
      "bawiki": {
        "badges": "...",
        "title": "Дуглас Адамс",
        "url": "https://ba.wikipedia.org/wiki/%D0%94%D1%83%D0%B3%D0%BB%D0%B0%D1%81_%D0%90%D0%B4%D0%B0%D0%BC%D1%81"
      },
      "be_x_oldwiki": {
        "badges": "...",
        "title": "Дуглас Адамз",
        "url": "https://be-tarask.wikipedia.org/wiki/%D0%94%D1%83%D0%B3%D0%BB%D0%B0%D1%81_%D0%90%D0%B4%D0%B0%D0%BC%D0%B7"
      }
    },
    "statements": {
      "P1005": [
        "..."
      ],
      "P1006": [
        "..."
      ],
      "P10069": [
        "..."
      ],
      "P101": [
        "..."
      ],
      "P1015": [
        "..."
      ],
      "P10227": [
        "..."
      ],
      "P10234": [
        "..."
      ],
      "P10266": [
        "..."
      ],
      "P10291": [
        "..."
      ],
      "P103": [
        "..."
      ],
      "P10302": [
        "..."
      ],
      "P10337": [
        "..."
      ]
    },
    "type": "item"
  },
  "event": {
    "date_created": "2026-11-27T09:03:48.488222Z",
    "date_published": "2026-11-27T09:03:48.488222Z",
    "identifier": "688d37a0-840d-45ee-9f51-e1ff308d3452",
    "type": "update"
  },
  "identifier": 138,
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
  "name": "Q42",
  "namespace": {
    "identifier": 0
  },
  "previous_version": {
    "identifier": 2575049158,
    "namespace": {
      "identifier": 0
    }
  },
  "url": "https://www.wikidata.org/wiki/Q42"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `date_created` | ISO 8601 timestamp indicating when the Wikidata entity was first created. |
| `date_modified` | ISO 8601 timestamp indicating the latest modification date and time of the entity. |
| `date_previously_modified` | ISO 8601 timestamp indicating the revision date immediately prior to the latest edit. |
| `entity.aliases` | Object mapping language subtag codes to arrays of alternative names and aliases. |
| `entity.aliases.mul[]` | Alternative names or spellings applicable across multiple languages. |
| `entity.descriptions` | Object mapping language subtag codes to short explanatory descriptions of the entity. |
| `entity.descriptions.en` | Short summary description of the entity in English. |

### Notes

- Pass a Wikidata QID (such as `Q42`) into the `identifier` request field.
- Use the `fields` array with dot notation (such as `entity.labels.en`) to restrict the response payload and avoid timeouts on large records.
- To resolve property IDs found inside item statements into human-readable definitions, use [wikipedia/wikidata-property](/apis/wikipedia/wikidata-property).
- Data comes from Wikipedia and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wikipedia/wikidata-item.json`](../../../catalog/models/wikipedia/wikidata-item.json) · Store page: https://www.sandbase.ai/model/wikipedia/wikidata-item
