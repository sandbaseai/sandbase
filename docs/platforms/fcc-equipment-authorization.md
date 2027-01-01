# FCC Equipment Authorization API: 7 endpoints with pricing and code examples

Call 7 FCC Equipment Authorization endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`apps-fcc/get-application-exhibits`](../models/apps-fcc/get-application-exhibits.md) | After search_authorizations or lookup_fcc_id, with a row's application_id and fcc_id, to list test reports, photos, manuals and other… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=apps-fcc%2Fget-application-exhibits#inspect) |
| [`apps-fcc/get-application-grant`](../models/apps-fcc/get-application-grant.md) | After search_authorizations or lookup_fcc_id, with a row's application_id and fcc_id, for the authorized technical parameters and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=apps-fcc%2Fget-application-grant#inspect) |
| [`apps-fcc/list-tcbs`](../models/apps-fcc/list-tcbs.md) | List FCC-recognized Telecommunication Certification Bodies, scopes, and contact details by filtering on TCB code, organization name, city,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=apps-fcc%2Flist-tcbs#inspect) |
| [`apps-fcc/list-test-firms`](../models/apps-fcc/list-test-firms.md) | To find accredited test laboratories recognized by the FCC, by name or city. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=apps-fcc%2Flist-test-firms#inspect) |
| [`apps-fcc/lookup-fcc-id`](../models/apps-fcc/lookup-fcc-id.md) | When you have an FCC ID (from a device label) and want its filings and their application_id for exhibits and grant detail. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=apps-fcc%2Flookup-fcc-id#inspect) |
| [`apps-fcc/search-authorizations`](../models/apps-fcc/search-authorizations.md) | To find FCC equipment authorization filings by grantee, applicant, date range or technical filters; use lookup_fcc_id for one exact FCC ID. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=apps-fcc%2Fsearch-authorizations#inspect) |
| [`apps-fcc/search-grantees`](../models/apps-fcc/search-grantees.md) | To resolve a company to its grantee code(s) before an FCC ID search, or to look up who holds a grantee code. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=apps-fcc%2Fsearch-grantees#inspect) |

## Quick start

[Preview `apps-fcc/get-application-exhibits` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=apps-fcc%2Fget-application-exhibits) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "apps-fcc/get-application-exhibits", "application_id": "q1dhN6Wq1ePi3QQOGoeGRQ==", "fcc_id": "IPH-10A154"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
