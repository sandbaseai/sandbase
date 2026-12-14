# FDA API: 27 endpoints with pricing and code examples

Call 27 FDA endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`fda/adverse-events-device-events`](../models/fda/adverse-events-device-events.md) | Post-market device safety: reports for a device or manufacturer in a period, deaths or injuries reported with a device, which problems are… | about $0.01 per call |
| [`fda/approvals-first-generics`](../models/fda/approvals-first-generics.md) | Loss of exclusivity in practice: when the first generic of a brand was approved and by whom. | about $0.01 per call |
| [`fda/approvals-novel-drug-approvals`](../models/fda/approvals-novel-drug-approvals.md) | Launch tracking: which new drugs FDA approved this year or in a past year (2021 on), or when a given new drug was approved. | about $0.01 per call |
| [`fda/biologics-cell-gene-therapies`](../models/fda/biologics-cell-gene-therapies.md) | Which cell and gene therapies FDA has approved, when, by whom, and when their exclusivities end. | about $0.01 per call |
| [`fda/biologics-purple-book`](../models/fda/biologics-purple-book.md) | Biologic loss of exclusivity: when a reference product's 12-year exclusivity ends, which biosimilars and interchangeables cite a reference… | about $0.01 per call |
| [`fda/devices-device-classifications`](../models/fda/devices-device-classifications.md) | What a product code means and how it is regulated, which product codes a regulation covers, or the class III codes for a device type. | about $0.01 per call |
| [`fda/devices-device-udi`](../models/fda/devices-device-udi.md) | Identify a device from a UDI barcode or DI, list a brand's or company's GUDID versions and models, or link a marketed device to its 510(k)… | about $0.01 per call |
| [`fda/devices-pma-approvals`](../models/fda/devices-pma-approvals.md) | Class III device approvals: a PMA's supplement history (pma_number P160048), PMA approvals for a device, applicant or product code in a… | about $0.01 per call |
| [`fda/patent-challenges-paragraph-iv-certifications`](../models/fda/patent-challenges-paragraph-iv-certifications.md) | Small-molecule loss of exclusivity: whether generic makers have challenged a brand's patents and when, whether 180-day exclusivity is… | about $0.01 per call |
| [`fda/records-complete-response-letter`](../models/fda/records-complete-response-letter.md) | Read the deficiencies FDA cited and the steps it asked for in a CRL, after complete_response_letters or straight from an NDA or BLA number. | about $0.01 per call |
| [`fda/records-complete-response-letters`](../models/fda/records-complete-response-letters.md) | Find CRLs issued in a time window, to a company, for an application or citing a deficiency such as "Form 483" or immunogenicity. | about $0.01 per call |
| [`fda/records-device-clearances`](../models/fda/records-device-clearances.md) | Search device 510(k) submission decision records and resolve a k_number. | about $0.01 per call |
| [`fda/records-device-recalls`](../models/fda/records-device-recalls.md) | Search medical device enforcement recall records and resolve a recall_number. | about $0.01 per call |
| [`fda/records-drug-application-documents`](../models/fda/records-drug-application-documents.md) | Find an application's approval letters, labels or FDA reviews and their dates, e.g. | about $0.01 per call |
| [`fda/records-drug-applications`](../models/fda/records-drug-applications.md) | Search Drugs@FDA applications and submission histories, or resolve an application_number. | about $0.01 per call |
| [`fda/records-drug-events`](../models/fda/records-drug-events.md) | FAERS drug adverse event reports: patient reactions, suspect and concomitant drugs, seriousness and reporter qualification. | about $0.01 per call |
| [`fda/records-drug-labels`](../models/fda/records-drug-labels.md) | Search structured drug labeling and resolve a source label id. | about $0.01 per call |
| [`fda/records-drug-ndc`](../models/fda/records-drug-ndc.md) | NDC Directory product listings: product NDC, brand and generic names, labeler, dosage form, route, active ingredients, marketing category… | about $0.01 per call |
| [`fda/records-drug-recalls`](../models/fda/records-drug-recalls.md) | Search drug enforcement recall records, including classification, reason and recall status. | about $0.01 per call |
| [`fda/records-drug-shortages`](../models/fda/records-drug-shortages.md) | FDA drug shortage entries: generic name, company, presentation, status (Current, Resolved, To Be Discontinued), therapeutic category and… | about $0.01 per call |
| [`fda/records-food-recalls`](../models/fda/records-food-recalls.md) | Search food enforcement recall records and resolve a recall_number. | about $0.01 per call |
| [`fda/records-orange-book`](../models/fda/records-orange-book.md) | Check generic equivalence ratings, patent expiries, patent use codes and exclusivities for a drug, e.g. | about $0.01 per call |
| [`fda/records-orphan-designation`](../models/fda/records-orphan-designation.md) | Get a clean record for a pasted OOPD page (detailedIndex.cfm?cfgridkey=...) or re-read a designation found with orphan_designations. | about $0.01 per call |
| [`fda/records-orphan-designations`](../models/fda/records-orphan-designations.md) | Find orphan designations for a disease or drug, a sponsor's orphan programs, orphan approvals in a time window, or when a drug's orphan… | about $0.01 per call |
| [`fda/records-warning-letter`](../models/fda/records-warning-letter.md) | Read the violations, cited regulations and requested corrective actions in a letter found with warning_letters, or a pasted fda.gov… | about $0.01 per call |
| [`fda/records-warning-letters`](../models/fda/records-warning-letters.md) | Find warning letters about a company, product, ingredient or violation type, or recent letters from one FDA center. | about $0.01 per call |
| [`fda/substances-substances`](../models/fda/substances-substances.md) | Resolve an ingredient to its UNII or a UNII to its names, map between CAS, ATC, MeSH and RxNorm codes, or find a salt's active moiety. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/adverse-events-device-events"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
