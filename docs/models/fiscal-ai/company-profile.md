# Fiscal.ai Company Profile API: pricing, parameters and code examples

`fiscal-ai/company-profile` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.06 per call · **Modes:** sync

Call first when starting from a company name or ticker: it returns every other identifier, so one call here makes the rest of this provider addressable.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.06)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/company-profile"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/company-profile', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/company-profile", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/company-profile", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/company-profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key. Use when a company has no ticker, or after a rename.  |
| `figi` | string |  | OpenFIGI identifier of the security. Licensed identifier.  |
| `fscl` | string |  | Fiscal.ai's stable company identifier, the `companyFiscalIdentifier` field. The only identifier that survives a ticker change or a relisting, so prefer it when carrying a company between calls.  |
| `isin` | string |  | ISIN of the security. Licensed identifier.  |
| `cusip` | string |  | CUSIP of the security. Licensed identifier.  |
| `ticker` | string |  | Ticker symbol, for example MSFT. Only unique within an exchange, so pass `exchange` with it.  |
| `exchange` | string |  | Exchange code for `ticker`, for example NASDAQ, or a MIC code for a non-US/CA listing.  |
| `companyKey` | string |  | Exchange and ticker joined by an underscore: `NASDAQ_MSFT` for US and Canadian listings, or MIC code and ticker elsewhere, as in `XWAR_PKN`.  |

## Details

One company, with its listings and its peers.

### When to use

Call first when starting from a company name or ticker: it returns every other identifier, so one call here makes the rest of this provider addressable. Also the only place peers and secondary listings are published.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/company-profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `fscl` | string | No | Fiscal.ai's stable company identifier, the `companyFiscalIdentifier` field. The only identifier that survives a ticker change or a relisting, so prefer it when carrying a company between calls. |
| `companyKey` | string | No | Exchange and ticker joined by an underscore: `NASDAQ_MSFT` for US and Canadian listings, or MIC code and ticker elsewhere, as in `XWAR_PKN`. |
| `ticker` | string | No | Ticker symbol, for example MSFT. Only unique within an exchange, so pass `exchange` with it. |
| `exchange` | string | No | Exchange code for `ticker`, for example NASDAQ, or a MIC code for a non-US/CA listing. |
| `cusip` | string | No | CUSIP of the security. Licensed identifier. |
| `isin` | string | No | ISIN of the security. Licensed identifier. |
| `figi` | string | No | OpenFIGI identifier of the security. Licensed identifier. |
| `cik` | string | No | SEC Central Index Key. Use when a company has no ticker, or after a rename. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "companyFiscalIdentifier": "<companyFiscalIdentifier>",
  "companyKey": "<companyKey>",
  "displayNameEnglish": "<displayNameEnglish>",
  "legalNameEnglish": "<legalNameEnglish>",
  "tradeNameEnglish": "<tradeNameEnglish>",
  "legalNameNative": {},
  "tradeNameNative": {},
  "companyType": "<companyType>",
  "companyStatus": "<companyStatus>",
  "headquartersCountryCode": "<headquartersCountryCode>",
  "headquartersCountryName": "<headquartersCountryName>",
  "headquartersRegion": "<headquartersRegion>",
  "legalDomicileCountryCode": "<legalDomicileCountryCode>",
  "legalDomicileCountryName": "<legalDomicileCountryName>",
  "descriptionShort": "<descriptionShort>",
  "descriptionLong": "<descriptionLong>",
  "chiefExecutiveOfficer": "<chiefExecutiveOfficer>",
  "foundingYear": 0,
  "ipoYear": 0,
  "sector": "<sector>",
  "industryGroup": "<industryGroup>",
  "industry": "<industry>",
  "subIndustry": "<subIndustry>",
  "reportingTemplate": "<reportingTemplate>",
  "cik": "<cik>",
  "marketCapUsd": 0,
  "primaryListing": {},
  "secondaryListings": [],
  "peers": [],
  "companyId": 0,
  "reportingCurrency": "<reportingCurrency>",
  "updatedAt": 0,
  "earningsFilingDate": "<earningsFilingDate>",
  "availableDatasets": [],
  "financialPeriodsAvailable": []
}
```

### Notes

- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/company-profile.json`](../../../catalog/models/fiscal-ai/company-profile.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/company-profile
