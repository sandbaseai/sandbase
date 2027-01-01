# FDA API: 28 endpoints with pricing and code examples

Call 28 FDA endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search FDA in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22FDA%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fda/adverse-events-device-events`](../models/fda/adverse-events-device-events.md) | Post-market device safety: reports for a device or manufacturer in a period, deaths or injuries reported with a device, which problems are… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Fadverse-events-device-events#inspect) |
| [`fda/approvals-first-generics`](../models/fda/approvals-first-generics.md) | Loss of exclusivity in practice: when the first generic of a brand was approved and by whom. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Fapprovals-first-generics#inspect) |
| [`fda/approvals-novel-drug-approvals`](../models/fda/approvals-novel-drug-approvals.md) | Launch tracking: which new drugs FDA approved this year or in a past year (2021 on), or when a given new drug was approved. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Fapprovals-novel-drug-approvals#inspect) |
| [`fda/biologics-cell-gene-therapies`](../models/fda/biologics-cell-gene-therapies.md) | Which cell and gene therapies FDA has approved, when, by whom, and when their exclusivities end. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Fbiologics-cell-gene-therapies#inspect) |
| [`fda/biologics-purple-book`](../models/fda/biologics-purple-book.md) | Biologic loss of exclusivity: when a reference product's 12-year exclusivity ends, which biosimilars and interchangeables cite a reference… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Fbiologics-purple-book#inspect) |
| [`fda/devices-device-classifications`](../models/fda/devices-device-classifications.md) | What a product code means and how it is regulated, which product codes a regulation covers, or the class III codes for a device type. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Fdevices-device-classifications#inspect) |
| [`fda/devices-device-udi`](../models/fda/devices-device-udi.md) | Identify a device from a UDI barcode or DI, list a brand's or company's GUDID versions and models, or link a marketed device to its 510(k)… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Fdevices-device-udi#inspect) |
| [`fda/devices-pma-approvals`](../models/fda/devices-pma-approvals.md) | Class III device approvals: a PMA's supplement history (pma_number P160048), PMA approvals for a device, applicant or product code in a… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Fdevices-pma-approvals#inspect) |
| [`fda/patent-challenges-paragraph-iv-certifications`](../models/fda/patent-challenges-paragraph-iv-certifications.md) | Small-molecule loss of exclusivity: whether generic makers have challenged a brand's patents and when, whether 180-day exclusivity is… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Fpatent-challenges-paragraph-iv-certifications#inspect) |
| [`fda/recall-stats`](../models/fda/recall-stats.md) | Retrieve aggregated recall totals for drugs and food products grouped by risk classification, firm name, or release year. | [$0.027583 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=fda%2Frecall-stats#inspect) |
| [`fda/records-complete-response-letter`](../models/fda/records-complete-response-letter.md) | Read the deficiencies FDA cited and the steps it asked for in a CRL, after complete_response_letters or straight from an NDA or BLA number. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Frecords-complete-response-letter#inspect) |
| [`fda/records-complete-response-letters`](../models/fda/records-complete-response-letters.md) | Find CRLs issued in a time window, to a company, for an application or citing a deficiency such as "Form 483" or immunogenicity. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Frecords-complete-response-letters#inspect) |
| [`fda/records-device-clearances`](../models/fda/records-device-clearances.md) | Search device 510(k) submission decision records and resolve a k_number. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Frecords-device-clearances#inspect) |
| [`fda/records-device-recalls`](../models/fda/records-device-recalls.md) | Search medical device enforcement recall records and resolve a recall_number. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Frecords-device-recalls#inspect) |
| [`fda/records-drug-application-documents`](../models/fda/records-drug-application-documents.md) | Pull FDA regulatory documents, approval letters, and product labels across NDA, ANDA, or BLA submissions using a formatted drug… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Frecords-drug-application-documents#inspect) |
| [`fda/records-drug-applications`](../models/fda/records-drug-applications.md) | Search Drugs@FDA applications and submission histories, or resolve an application_number. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Frecords-drug-applications#inspect) |
| [`fda/records-drug-events`](../models/fda/records-drug-events.md) | FAERS drug adverse event reports: patient reactions, suspect and concomitant drugs, seriousness and reporter qualification. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Frecords-drug-events#inspect) |
| [`fda/records-drug-labels`](../models/fda/records-drug-labels.md) | Search structured drug labeling and resolve a source label id. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Frecords-drug-labels#inspect) |
| [`fda/records-drug-ndc`](../models/fda/records-drug-ndc.md) | NDC Directory product listings: product NDC, brand and generic names, labeler, dosage form, route, active ingredients, marketing category… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Frecords-drug-ndc#inspect) |
| [`fda/records-drug-recalls`](../models/fda/records-drug-recalls.md) | Search drug enforcement recall records, including classification, reason and recall status. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Frecords-drug-recalls#inspect) |
| [`fda/records-drug-shortages`](../models/fda/records-drug-shortages.md) | FDA drug shortage entries: generic name, company, presentation, status (Current, Resolved, To Be Discontinued), therapeutic category and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Frecords-drug-shortages#inspect) |
| [`fda/records-food-recalls`](../models/fda/records-food-recalls.md) | Search food enforcement recall records and resolve a recall_number. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Frecords-food-recalls#inspect) |
| [`fda/records-orange-book`](../models/fda/records-orange-book.md) | Search FDA Orange Book records for TE codes, RLD status, patents, and exclusivities by drug trade name, active ingredient, or application… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Frecords-orange-book#inspect) |
| [`fda/records-orphan-designation`](../models/fda/records-orphan-designation.md) | Get a clean record for a pasted OOPD page (detailedIndex.cfm?cfgridkey=...) or re-read a designation found with orphan_designations. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Frecords-orphan-designation#inspect) |
| [`fda/records-orphan-designations`](../models/fda/records-orphan-designations.md) | Find orphan designations for a disease or drug, a sponsor's orphan programs, orphan approvals in a time window, or when a drug's orphan… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Frecords-orphan-designations#inspect) |
| [`fda/records-warning-letter`](../models/fda/records-warning-letter.md) | Read the violations, cited regulations and requested corrective actions in a letter found with warning_letters, or a pasted fda.gov… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Frecords-warning-letter#inspect) |
| [`fda/records-warning-letters`](../models/fda/records-warning-letters.md) | Find warning letters about a company, product, ingredient or violation type, or recent letters from one FDA center. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Frecords-warning-letters#inspect) |
| [`fda/substances-substances`](../models/fda/substances-substances.md) | Resolve an ingredient to its UNII or a UNII to its names, map between CAS, ATC, MeSH and RxNorm codes, or find a salt's active moiety. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fda%2Fsubstances-substances#inspect) |

## Quick start

[Preview `fda/adverse-events-device-events` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fda%2Fadverse-events-device-events) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/adverse-events-device-events"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
