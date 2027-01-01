# Microsoft Ad Library API: 8 endpoints with pricing and code examples

Call 8 Microsoft Ad Library endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`adlibrary-ads-microsoft/get-ad`](../models/adlibrary-ads-microsoft/get-ad.md) | Use with an ad_id from search_ads, or a https://adlibrary.ads.microsoft.com/ad/<id> link, to answer how long an ad has run, how many… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=adlibrary-ads-microsoft%2Fget-ad#inspect) |
| [`adlibrary-ads-microsoft/get-advertiser`](../models/adlibrary-ads-microsoft/get-advertiser.md) | Use to check who is behind an ad (advertiser_id from search_ads or get_ad) or a https://adlibrary.ads.microsoft.com/advertiser/<id> link. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=adlibrary-ads-microsoft%2Fget-advertiser#inspect) |
| [`adlibrary-ads-microsoft/search-ads`](../models/adlibrary-ads-microsoft/search-ads.md) | Use for competitor ads, ad creatives and ad copy research on Bing: all ads of one advertiser (advertiser_id from search_advertisers,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=adlibrary-ads-microsoft%2Fsearch-ads#inspect) |
| [`adlibrary-ads-microsoft/search-advertisers`](../models/adlibrary-ads-microsoft/search-advertisers.md) | Start here for 'Bing ads for <brand>' or 'which ads does <company> run on Microsoft Advertising': take the advertiser_id into search_ads. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=adlibrary-ads-microsoft%2Fsearch-advertisers#inspect) |
| [`microsoft-ad-library/ads-get`](../models/microsoft-ad-library/ads-get.md) | Read one Bing ad with its details: first and last date it served in the EU or EEA, its total EU impressions as a range (such as 500K -… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=microsoft-ad-library%2Fads-get#inspect) |
| [`microsoft-ad-library/ads-search`](../models/microsoft-ad-library/ads-search.md) | List the Bing search ads an advertiser ran in the EU and EEA, or ads whose copy matches some words: headline, description, display and… | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=microsoft-ad-library%2Fads-search#inspect) |
| [`microsoft-ad-library/advertisers-get`](../models/microsoft-ad-library/advertisers-get.md) | Read one Microsoft Advertising advertiser by id. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=microsoft-ad-library%2Fadvertisers-get#inspect) |
| [`microsoft-ad-library/advertisers-search`](../models/microsoft-ad-library/advertisers-search.md) | Find the Microsoft Advertising advertiser id for a company name, before listing its Bing ads with ads/search. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=microsoft-ad-library%2Fadvertisers-search#inspect) |

## Quick start

[Preview `adlibrary-ads-microsoft/get-ad` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=adlibrary-ads-microsoft%2Fget-ad) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "adlibrary-ads-microsoft/get-ad", "ad_id": 71056221548107}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
