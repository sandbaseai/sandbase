# Data APIs with a shared free quota by platform

203 endpoints across 27 platforms · snapshot 2027-01-02T00:41:55Z

Choose a platform, then open an endpoint for its schema and code examples. Required inputs are top-level fields. A dash means no required fields are listed.

Your organization shares 100 free calls per day across all eligible APIs. Extra calls may be billed at the listed rate. Check the current price with `sandbase inspect app-store/search` (replace the example ID) and check remaining calls with `sandbase balance`.

同一组织每天共享 100 次免费调用，超额可能按标价收费。下表列出每次调用的美元标价。点击「查额度」查看该接口的适用条件和剩余额度查询方法。

[Check eligibility and remaining calls](https://sandbaseai.github.io/cli/api-quota/) · [查询额度](https://sandbaseai.github.io/cli/zh/api-quota/) · [All platforms](../platforms/README.md)

[App Store (1)](#quota-app-store) · [Bilibili (10)](#quota-bilibili) · [Bing Maps (1)](#quota-bing-maps) · [Douban (1)](#quota-douban) · [Douyin (37)](#quota-douyin) · [DuckDuckGo (1)](#quota-duckduckgo) · [FRED (3)](#quota-fred) · [Google Play (1)](#quota-google-play) · [IMDb (1)](#quota-imdb) · [Instagram (24)](#quota-instagram) · [Kuaishou (7)](#quota-kuaishou) · [Lemon8 (3)](#quota-lemon8) · [Pipixia (4)](#quota-pipixia) · [Polymarket (21)](#quota-polymarket) · [Reddit (2)](#quota-reddit) · [Semrush (2)](#quota-semrush) · [Telegram (2)](#quota-telegram) · [Threads (4)](#quota-threads) · [TikTok (27)](#quota-tiktok) · [Toutiao (2)](#quota-toutiao) · [Twitter (6)](#quota-twitter) · [Weibo (15)](#quota-weibo) · [Xigua (1)](#quota-xigua) · [Yelp (1)](#quota-yelp) · [YouTube (11)](#quota-youtube) · [Zhihu (13)](#quota-zhihu) · [Zillow (2)](#quota-zillow)

<a name="quota-app-store"></a>

## App Store

[All App Store endpoints](../platforms/app-store.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=App%20Store%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=App%20Store%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`app-store/search`](../models/app-store/search.md)<br>App Store Catalog Search | `term` | 0.00015 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=app-store%2Fsearch) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=app-store%2Fsearch) |

<a name="quota-bilibili"></a>

## Bilibili

[All Bilibili endpoints](../platforms/bilibili.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Bilibili%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=Bilibili%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`bilibili/app/one-video`](../models/bilibili/app/one-video.md)<br>Bilibili App Single Video Details | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=bilibili%2Fapp%2Fone-video) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=bilibili%2Fapp%2Fone-video) |
| [`bilibili/app/search-all`](../models/bilibili/app/search-all.md)<br>Bilibili App Search All | `keyword` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=bilibili%2Fapp%2Fsearch-all) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=bilibili%2Fapp%2Fsearch-all) |
| [`bilibili/app/search-by-type`](../models/bilibili/app/search-by-type.md)<br>Bilibili App Categorized Search | `keyword` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=bilibili%2Fapp%2Fsearch-by-type) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=bilibili%2Fapp%2Fsearch-by-type) |
| [`bilibili/web/general-search`](../models/bilibili/web/general-search.md)<br>Bilibili Web General Search | `keyword`, `order`, `page`, `page_size` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=bilibili%2Fweb%2Fgeneral-search) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=bilibili%2Fweb%2Fgeneral-search) |
| [`bilibili/web/user-post-videos`](../models/bilibili/web/user-post-videos.md)<br>Bilibili User Post Videos | `uid` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=bilibili%2Fweb%2Fuser-post-videos) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=bilibili%2Fweb%2Fuser-post-videos) |
| [`bilibili/web/user-post-videos-v2`](../models/bilibili/web/user-post-videos-v2.md)<br>Bilibili User Post Videos (V2) | `uid` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=bilibili%2Fweb%2Fuser-post-videos-v2) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=bilibili%2Fweb%2Fuser-post-videos-v2) |
| [`bilibili/web/user-profile`](../models/bilibili/web/user-profile.md)<br>Bilibili User Profile | `uid` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=bilibili%2Fweb%2Fuser-profile) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=bilibili%2Fweb%2Fuser-profile) |
| [`bilibili/web/user-relation-stat`](../models/bilibili/web/user-relation-stat.md)<br>Bilibili User Relation Statistics | `uid` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=bilibili%2Fweb%2Fuser-relation-stat) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=bilibili%2Fweb%2Fuser-relation-stat) |
| [`bilibili/web/video-comments`](../models/bilibili/web/video-comments.md)<br>Bilibili Video Comments (Web) | `bv_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=bilibili%2Fweb%2Fvideo-comments) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=bilibili%2Fweb%2Fvideo-comments) |
| [`bilibili/web/video-subtitle`](../models/bilibili/web/video-subtitle.md)<br>Bilibili Video Subtitle Details | `a_id`, `c_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=bilibili%2Fweb%2Fvideo-subtitle) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=bilibili%2Fweb%2Fvideo-subtitle) |

<a name="quota-bing-maps"></a>

## Bing Maps

[All Bing Maps endpoints](../platforms/bing-maps.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Bing%20Maps%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=Bing%20Maps%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`bing-maps/maps`](../models/bing-maps/maps.md)<br>Bing Maps Entity and Local Listings | — | 0.00015 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=bing-maps%2Fmaps) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=bing-maps%2Fmaps) |

<a name="quota-douban"></a>

## Douban

[All Douban endpoints](../platforms/douban.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Douban%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=Douban%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`douban/weekly-reputation-chart`](../models/douban/weekly-reputation-chart.md)<br>Douban Weekly Movie Reputation Chart | — | 0.014286 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douban%2Fweekly-reputation-chart) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douban%2Fweekly-reputation-chart) |

<a name="quota-douyin"></a>

## Douyin

[All Douyin endpoints](../platforms/douyin.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Douyin%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=Douyin%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`douyin/app-v3/brand-hot-search-list-detail`](../models/douyin/app-v3/brand-hot-search-list-detail.md)<br>Douyin Brand Hot Search List Detail | `category_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fapp-v3%2Fbrand-hot-search-list-detail) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fapp-v3%2Fbrand-hot-search-list-detail) |
| [`douyin/app-v3/hashtag-video-list`](../models/douyin/app-v3/hashtag-video-list.md)<br>Douyin Hashtag Video List | `ch_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fapp-v3%2Fhashtag-video-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fapp-v3%2Fhashtag-video-list) |
| [`douyin/app-v3/hot-search-list`](../models/douyin/app-v3/hot-search-list.md)<br>Douyin Hot Search List | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fapp-v3%2Fhot-search-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fapp-v3%2Fhot-search-list) |
| [`douyin/app-v3/music-video-list`](../models/douyin/app-v3/music-video-list.md)<br>Douyin Music Video List | `music_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fapp-v3%2Fmusic-video-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fapp-v3%2Fmusic-video-list) |
| [`douyin/app-v3/one-video`](../models/douyin/app-v3/one-video.md)<br>Douyin Single Video Details | `aweme_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fapp-v3%2Fone-video) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fapp-v3%2Fone-video) |
| [`douyin/app-v3/one-video-by-share-url`](../models/douyin/app-v3/one-video-by-share-url.md)<br>Douyin Single Video by Share URL | `share_url` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fapp-v3%2Fone-video-by-share-url) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fapp-v3%2Fone-video-by-share-url) |
| [`douyin/app-v3/one-video-v2`](../models/douyin/app-v3/one-video-v2.md)<br>Douyin Single Video Data (App V3) | `aweme_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fapp-v3%2Fone-video-v2) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fapp-v3%2Fone-video-v2) |
| [`douyin/app-v3/one-video-v3`](../models/douyin/app-v3/one-video-v3.md)<br>Douyin Video Detail | `aweme_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fapp-v3%2Fone-video-v3) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fapp-v3%2Fone-video-v3) |
| [`douyin/app-v3/series-video-list`](../models/douyin/app-v3/series-video-list.md)<br>Douyin Series Video List | `series_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fapp-v3%2Fseries-video-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fapp-v3%2Fseries-video-list) |
| [`douyin/app-v3/user-post-videos`](../models/douyin/app-v3/user-post-videos.md)<br>Douyin User Videos | `sec_user_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fapp-v3%2Fuser-post-videos) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fapp-v3%2Fuser-post-videos) |
| [`douyin/app-v3/user-profile`](../models/douyin/app-v3/user-profile.md)<br>Douyin User Profile (App V3) | `sec_user_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fapp-v3%2Fuser-profile) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fapp-v3%2Fuser-profile) |
| [`douyin/app-v3/user-series-list`](../models/douyin/app-v3/user-series-list.md)<br>Douyin User Series List | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fapp-v3%2Fuser-series-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fapp-v3%2Fuser-series-list) |
| [`douyin/app-v3/video-comment-replies`](../models/douyin/app-v3/video-comment-replies.md)<br>Douyin Video Comment Replies (App V3) | `comment_id`, `item_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fapp-v3%2Fvideo-comment-replies) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fapp-v3%2Fvideo-comment-replies) |
| [`douyin/app-v3/video-comments`](../models/douyin/app-v3/video-comments.md)<br>Douyin Video Comments | `aweme_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fapp-v3%2Fvideo-comments) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fapp-v3%2Fvideo-comments) |
| [`douyin/app-v3/video-mix-detail`](../models/douyin/app-v3/video-mix-detail.md)<br>Douyin Video Mix Detail | `mix_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fapp-v3%2Fvideo-mix-detail) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fapp-v3%2Fvideo-mix-detail) |
| [`douyin/app-v3/video-mix-post-list`](../models/douyin/app-v3/video-mix-post-list.md)<br>Douyin Video Mix Post List | `mix_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fapp-v3%2Fvideo-mix-post-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fapp-v3%2Fvideo-mix-post-list) |
| [`douyin/app-v3/video-statistics`](../models/douyin/app-v3/video-statistics.md)<br>Douyin Video Statistics | `aweme_ids` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fapp-v3%2Fvideo-statistics) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fapp-v3%2Fvideo-statistics) |
| [`douyin/billboard/hot-account-list`](../models/douyin/billboard/hot-account-list.md)<br>Douyin Hot Account List | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fbillboard%2Fhot-account-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fbillboard%2Fhot-account-list) |
| [`douyin/billboard/hot-category-list`](../models/douyin/billboard/hot-category-list.md)<br>Douyin Billboard Hot Category List | `billboard_type` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fbillboard%2Fhot-category-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fbillboard%2Fhot-category-list) |
| [`douyin/billboard/hot-total-hot-word-list`](../models/douyin/billboard/hot-total-hot-word-list.md)<br>Douyin Hot Content Words | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fbillboard%2Fhot-total-hot-word-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fbillboard%2Fhot-total-hot-word-list) |
| [`douyin/billboard/hot-total-list`](../models/douyin/billboard/hot-total-list.md)<br>Douyin Total Hot Billboard | `page`, `page_size`, `type` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fbillboard%2Fhot-total-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fbillboard%2Fhot-total-list) |
| [`douyin/index/brand-valid-info`](../models/douyin/index/brand-valid-info.md)<br>Douyin Brand Valid Information | `keyword_list` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Findex%2Fbrand-valid-info) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Findex%2Fbrand-valid-info) |
| [`douyin/index/item-query`](../models/douyin/index/item-query.md)<br>Douyin Index Video Search | `query` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Findex%2Fitem-query) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Findex%2Fitem-query) |
| [`douyin/search/user-search-v2`](../models/douyin/search/user-search-v2.md)<br>Douyin User Search (V2) | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fsearch%2Fuser-search-v2) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fsearch%2Fuser-search-v2) |
| [`douyin/web/live-im-fetch`](../models/douyin/web/live-im-fetch.md)<br>Douyin Room Danmaku Parameters | `room_id`, `user_unique_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fweb%2Flive-im-fetch) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fweb%2Flive-im-fetch) |
| [`douyin/web/one-video`](../models/douyin/web/one-video.md)<br>Douyin Single Video Details (V1) | `aweme_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fweb%2Fone-video) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fweb%2Fone-video) |
| [`douyin/web/sec-user-id`](../models/douyin/web/sec-user-id.md)<br>Douyin sec_user_id from URL | `url` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fweb%2Fsec-user-id) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fweb%2Fsec-user-id) |
| [`douyin/web/series-aweme`](../models/douyin/web/series-aweme.md)<br>Douyin Web Series Videos | `content_type`, `count`, `offset` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fweb%2Fseries-aweme) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fweb%2Fseries-aweme) |
| [`douyin/web/user-fans-list`](../models/douyin/web/user-fans-list.md)<br>Douyin Web User Fans List | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fweb%2Fuser-fans-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fweb%2Fuser-fans-list) |
| [`douyin/web/user-live-info-by-uid`](../models/douyin/web/user-live-info-by-uid.md)<br>Douyin User Stream Information by UID | `uid` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fweb%2Fuser-live-info-by-uid) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fweb%2Fuser-live-info-by-uid) |
| [`douyin/web/user-live-videos-by-room-id-v2`](../models/douyin/web/user-live-videos-by-room-id-v2.md)<br>Douyin Stream Data by Room ID (V2) | `room_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fweb%2Fuser-live-videos-by-room-id-v2) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fweb%2Fuser-live-videos-by-room-id-v2) |
| [`douyin/web/user-live-videos-by-sec-uid`](../models/douyin/web/user-live-videos-by-sec-uid.md)<br>Douyin User Broadcast Videos | `sec_uid` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fweb%2Fuser-live-videos-by-sec-uid) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fweb%2Fuser-live-videos-by-sec-uid) |
| [`douyin/web/user-post-videos`](../models/douyin/web/user-post-videos.md)<br>Douyin User Video Posts | `sec_user_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fweb%2Fuser-post-videos) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fweb%2Fuser-post-videos) |
| [`douyin/web/user-profile`](../models/douyin/web/user-profile.md)<br>Douyin User Profile (Web) | `sec_user_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fweb%2Fuser-profile) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fweb%2Fuser-profile) |
| [`douyin/web/user-profile-by-uid`](../models/douyin/web/user-profile-by-uid.md)<br>Douyin User Profile by UID | `uid` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fweb%2Fuser-profile-by-uid) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fweb%2Fuser-profile-by-uid) |
| [`douyin/web/user-profile-v2`](../models/douyin/web/user-profile-v2.md)<br>Douyin User Profile by Unique ID | `unique_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fweb%2Fuser-profile-v2) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fweb%2Fuser-profile-v2) |
| [`douyin/web/video-comments`](../models/douyin/web/video-comments.md)<br>Douyin Video Comments (Web) | `aweme_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fweb%2Fvideo-comments) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fweb%2Fvideo-comments) |

<a name="quota-duckduckgo"></a>

## DuckDuckGo

[All DuckDuckGo endpoints](../platforms/duckduckgo.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=DuckDuckGo%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=DuckDuckGo%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`duckduckgo/maps`](../models/duckduckgo/maps.md)<br>DuckDuckGo Maps | `q` | 0.00015 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=duckduckgo%2Fmaps) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=duckduckgo%2Fmaps) |

<a name="quota-fred"></a>

## FRED

[All FRED endpoints](../platforms/fred.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=FRED%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=FRED%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`fred/series`](../models/fred/series.md)<br>FRED Series | `series_id` | 1e-05 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=fred%2Fseries) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=fred%2Fseries) |
| [`fred/series-observations`](../models/fred/series-observations.md)<br>FRED Series Observations | `series_id` | 1e-05 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=fred%2Fseries-observations) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=fred%2Fseries-observations) |
| [`fred/series-search`](../models/fred/series-search.md)<br>FRED Series Search | `search_text` | 1e-05 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=fred%2Fseries-search) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=fred%2Fseries-search) |

<a name="quota-google-play"></a>

## Google Play

[All Google Play endpoints](../platforms/google-play.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Google%20Play%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=Google%20Play%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`google-play/reviews`](../models/google-play/reviews.md)<br>Google Play Reviews | `product_id` | 0.00015 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=google-play%2Freviews) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=google-play%2Freviews) |

<a name="quota-imdb"></a>

## IMDb

[All IMDb endpoints](../platforms/imdb.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=IMDb%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=IMDb%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`imdb/title-contribution-questions`](../models/imdb/title-contribution-questions.md)<br>IMDb Title Contribution Questions | `id` | 0.007143 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=imdb%2Ftitle-contribution-questions) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=imdb%2Ftitle-contribution-questions) |

<a name="quota-instagram"></a>

## Instagram

[All Instagram endpoints](../platforms/instagram.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Instagram%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=Instagram%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`instagram/v1/music-posts`](../models/instagram/v1/music-posts.md)<br>Instagram Music Posts (V1) | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv1%2Fmusic-posts) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv1%2Fmusic-posts) |
| [`instagram/v1/post-by-url`](../models/instagram/v1/post-by-url.md)<br>Instagram Post Details by URL | `post_url` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv1%2Fpost-by-url) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv1%2Fpost-by-url) |
| [`instagram/v1/user-info-by-id`](../models/instagram/v1/user-info-by-id.md)<br>Instagram User Profile by ID | `user_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv1%2Fuser-info-by-id) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv1%2Fuser-info-by-id) |
| [`instagram/v1/user-info-by-id-v2`](../models/instagram/v1/user-info-by-id-v2.md)<br>Instagram User Details by ID (V2) | `user_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv1%2Fuser-info-by-id-v2) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv1%2Fuser-info-by-id-v2) |
| [`instagram/v1/user-info-by-username`](../models/instagram/v1/user-info-by-username.md)<br>Instagram User Info by Username | `username` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv1%2Fuser-info-by-username) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv1%2Fuser-info-by-username) |
| [`instagram/v1/user-posts`](../models/instagram/v1/user-posts.md)<br>Instagram User Posts (V1) | `user_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv1%2Fuser-posts) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv1%2Fuser-posts) |
| [`instagram/v2/comment-replies`](../models/instagram/v2/comment-replies.md)<br>Instagram Comment Replies (V2) | `code_or_url`, `comment_id` | 0.002 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv2%2Fcomment-replies) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv2%2Fcomment-replies) |
| [`instagram/v2/hashtag-posts`](../models/instagram/v2/hashtag-posts.md)<br>Instagram Hashtag Posts (V2) | `keyword` | 0.002 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv2%2Fhashtag-posts) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv2%2Fhashtag-posts) |
| [`instagram/v2/location-posts`](../models/instagram/v2/location-posts.md)<br>Instagram Location Posts (V2) | `location_id` | 0.002 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv2%2Flocation-posts) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv2%2Flocation-posts) |
| [`instagram/v2/post-comments`](../models/instagram/v2/post-comments.md)<br>Instagram Post Comments (V2) | `code_or_url` | 0.002 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv2%2Fpost-comments) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv2%2Fpost-comments) |
| [`instagram/v2/post-info`](../models/instagram/v2/post-info.md)<br>Instagram Post Details (V2) | `code_or_url` | 0.002 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv2%2Fpost-info) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv2%2Fpost-info) |
| [`instagram/v2/post-likes`](../models/instagram/v2/post-likes.md)<br>Instagram Post Likes (V2) | `code_or_url` | 0.002 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv2%2Fpost-likes) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv2%2Fpost-likes) |
| [`instagram/v2/search-hashtags`](../models/instagram/v2/search-hashtags.md)<br>Instagram Hashtag Search (V2) | `keyword` | 0.002 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv2%2Fsearch-hashtags) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv2%2Fsearch-hashtags) |
| [`instagram/v2/search-locations`](../models/instagram/v2/search-locations.md)<br>Instagram Location Search | `keyword` | 0.002 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv2%2Fsearch-locations) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv2%2Fsearch-locations) |
| [`instagram/v2/search-reels`](../models/instagram/v2/search-reels.md)<br>Instagram Reels Search | `keyword` | 0.002 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv2%2Fsearch-reels) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv2%2Fsearch-reels) |
| [`instagram/v2/similar-users`](../models/instagram/v2/similar-users.md)<br>Instagram Similar Users (V2) | — | 0.002 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv2%2Fsimilar-users) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv2%2Fsimilar-users) |
| [`instagram/v2/user-followers`](../models/instagram/v2/user-followers.md)<br>Instagram User Followers (V2) | — | 0.002 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv2%2Fuser-followers) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv2%2Fuser-followers) |
| [`instagram/v2/user-following`](../models/instagram/v2/user-following.md)<br>Instagram User Following | — | 0.002 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv2%2Fuser-following) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv2%2Fuser-following) |
| [`instagram/v2/user-info`](../models/instagram/v2/user-info.md)<br>Instagram User Profile | — | 0.002 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv2%2Fuser-info) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv2%2Fuser-info) |
| [`instagram/v2/user-posts`](../models/instagram/v2/user-posts.md)<br>Instagram User Posts (V2) | — | 0.002 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv2%2Fuser-posts) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv2%2Fuser-posts) |
| [`instagram/v2/user-reels`](../models/instagram/v2/user-reels.md)<br>Instagram User Reels (V2) | — | 0.002 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv2%2Fuser-reels) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv2%2Fuser-reels) |
| [`instagram/v2/user-stories`](../models/instagram/v2/user-stories.md)<br>Instagram User Stories (V2) | — | 0.002 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv2%2Fuser-stories) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv2%2Fuser-stories) |
| [`instagram/v2/user-tagged-posts`](../models/instagram/v2/user-tagged-posts.md)<br>Instagram User Tagged Posts (V2) | — | 0.002 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv2%2Fuser-tagged-posts) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv2%2Fuser-tagged-posts) |
| [`instagram/v3/user-id-by-username`](../models/instagram/v3/user-id-by-username.md)<br>Instagram User ID Lookup | `username` | 0.008 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv3%2Fuser-id-by-username) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv3%2Fuser-id-by-username) |

<a name="quota-kuaishou"></a>

## Kuaishou

[All Kuaishou endpoints](../platforms/kuaishou.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Kuaishou%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=Kuaishou%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`kuaishou/app/music-ranking`](../models/kuaishou/app/music-ranking.md)<br>Kuaishou Music Ranking | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=kuaishou%2Fapp%2Fmusic-ranking) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=kuaishou%2Fapp%2Fmusic-ranking) |
| [`kuaishou/app/one-video`](../models/kuaishou/app/one-video.md)<br>Kuaishou Video Details (V1) | `photo_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=kuaishou%2Fapp%2Fone-video) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=kuaishou%2Fapp%2Fone-video) |
| [`kuaishou/app/shopping-top-list`](../models/kuaishou/app/shopping-top-list.md)<br>Kuaishou Shopping Top List | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=kuaishou%2Fapp%2Fshopping-top-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=kuaishou%2Fapp%2Fshopping-top-list) |
| [`kuaishou/app/user-live-info`](../models/kuaishou/app/user-live-info.md)<br>Kuaishou User Broadcast Details | `user_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=kuaishou%2Fapp%2Fuser-live-info) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=kuaishou%2Fapp%2Fuser-live-info) |
| [`kuaishou/app/video-comment`](../models/kuaishou/app/video-comment.md)<br>Kuaishou Video Comments (App) | `photo_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=kuaishou%2Fapp%2Fvideo-comment) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=kuaishou%2Fapp%2Fvideo-comment) |
| [`kuaishou/share-url-resolve`](../models/kuaishou/share-url-resolve.md)<br>Kuaishou Resolved Share Links | `shareUrl` | 0.014286 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=kuaishou%2Fshare-url-resolve) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=kuaishou%2Fshare-url-resolve) |
| [`kuaishou/web/user-info`](../models/kuaishou/web/user-info.md)<br>Kuaishou Web User Info | `user_id` | 0.002 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=kuaishou%2Fweb%2Fuser-info) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=kuaishou%2Fweb%2Fuser-info) |

<a name="quota-lemon8"></a>

## Lemon8

[All Lemon8 endpoints](../platforms/lemon8.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Lemon8%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=Lemon8%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`lemon8/app/post-comment-list`](../models/lemon8/app/post-comment-list.md)<br>Lemon8 Post Comments List | `group_id`, `item_id`, `media_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=lemon8%2Fapp%2Fpost-comment-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=lemon8%2Fapp%2Fpost-comment-list) |
| [`lemon8/app/search`](../models/lemon8/app/search.md)<br>Lemon8 Keyword Search Results | `query` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=lemon8%2Fapp%2Fsearch) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=lemon8%2Fapp%2Fsearch) |
| [`lemon8/app/topic-post-list`](../models/lemon8/app/topic-post-list.md)<br>Lemon8 Topic Post List | `category`, `category_parameter`, `hashtag_name` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=lemon8%2Fapp%2Ftopic-post-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=lemon8%2Fapp%2Ftopic-post-list) |

<a name="quota-pipixia"></a>

## Pipixia

[All Pipixia endpoints](../platforms/pipixia.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Pipixia%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=Pipixia%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`pipixia/app/home-feed`](../models/pipixia/app/home-feed.md)<br>Pipixia App Home Feed | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=pipixia%2Fapp%2Fhome-feed) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=pipixia%2Fapp%2Fhome-feed) |
| [`pipixia/app/hot-search-board-list`](../models/pipixia/app/hot-search-board-list.md)<br>Pipixia Hot Search | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=pipixia%2Fapp%2Fhot-search-board-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=pipixia%2Fapp%2Fhot-search-board-list) |
| [`pipixia/app/post-detail`](../models/pipixia/app/post-detail.md)<br>Pipixia Post Detail | `cell_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=pipixia%2Fapp%2Fpost-detail) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=pipixia%2Fapp%2Fpost-detail) |
| [`pipixia/app/search`](../models/pipixia/app/search.md)<br>Pipixia Keyword Search | `keyword` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=pipixia%2Fapp%2Fsearch) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=pipixia%2Fapp%2Fsearch) |

<a name="quota-polymarket"></a>

## Polymarket

[All Polymarket endpoints](../platforms/polymarket.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Polymarket%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=Polymarket%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`polymarket/comments`](../models/polymarket/comments.md)<br>Polymarket Comments | — | 0.00044 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=polymarket%2Fcomments) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=polymarket%2Fcomments) |
| [`polymarket/comments-by-id`](../models/polymarket/comments-by-id.md)<br>Polymarket Comments by ID | `id` | 0.00044 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=polymarket%2Fcomments-by-id) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=polymarket%2Fcomments-by-id) |
| [`polymarket/comments-user-address`](../models/polymarket/comments-user-address.md)<br>Polymarket Comments by User Address | `user_address` | 0.00044 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=polymarket%2Fcomments-user-address) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=polymarket%2Fcomments-user-address) |
| [`polymarket/events`](../models/polymarket/events.md)<br>Polymarket Events | — | 0.00044 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=polymarket%2Fevents) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=polymarket%2Fevents) |
| [`polymarket/events-by-id`](../models/polymarket/events-by-id.md)<br>Polymarket Event by ID | `id` | 0.00044 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=polymarket%2Fevents-by-id) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=polymarket%2Fevents-by-id) |
| [`polymarket/events-keyset`](../models/polymarket/events-keyset.md)<br>Polymarket Keyset Events | — | 0.00044 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=polymarket%2Fevents-keyset) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=polymarket%2Fevents-keyset) |
| [`polymarket/events-slug`](../models/polymarket/events-slug.md)<br>Polymarket Event by Slug | `slug` | 0.00044 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=polymarket%2Fevents-slug) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=polymarket%2Fevents-slug) |
| [`polymarket/events-tags`](../models/polymarket/events-tags.md)<br>Polymarket Event Tags | `id` | 0.00044 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=polymarket%2Fevents-tags) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=polymarket%2Fevents-tags) |
| [`polymarket/holders`](../models/polymarket/holders.md)<br>Polymarket Market Holders | `condition` | 0.00044 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=polymarket%2Fholders) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=polymarket%2Fholders) |
| [`polymarket/live-volume`](../models/polymarket/live-volume.md)<br>Polymarket Live Event Volume | `event_id` | 0.00044 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=polymarket%2Flive-volume) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=polymarket%2Flive-volume) |
| [`polymarket/markets`](../models/polymarket/markets.md)<br>Polymarket Markets | — | 0.00044 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=polymarket%2Fmarkets) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=polymarket%2Fmarkets) |
| [`polymarket/markets-by-id`](../models/polymarket/markets-by-id.md)<br>Polymarket Market by ID | `id` | 0.00044 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=polymarket%2Fmarkets-by-id) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=polymarket%2Fmarkets-by-id) |
| [`polymarket/markets-keyset`](../models/polymarket/markets-keyset.md)<br>Polymarket Keyset Markets | — | 0.00044 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=polymarket%2Fmarkets-keyset) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=polymarket%2Fmarkets-keyset) |
| [`polymarket/markets-tags`](../models/polymarket/markets-tags.md)<br>Polymarket Market Tags by ID | `id` | 0.00044 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=polymarket%2Fmarkets-tags) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=polymarket%2Fmarkets-tags) |
| [`polymarket/oi`](../models/polymarket/oi.md)<br>Polymarket Open Interest | `condition` | 0.00044 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=polymarket%2Foi) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=polymarket%2Foi) |
| [`polymarket/public-profile`](../models/polymarket/public-profile.md)<br>Polymarket Public Profile by Wallet | `address` | 0.00044 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=polymarket%2Fpublic-profile) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=polymarket%2Fpublic-profile) |
| [`polymarket/series`](../models/polymarket/series.md)<br>Polymarket Series | — | 0.00044 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=polymarket%2Fseries) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=polymarket%2Fseries) |
| [`polymarket/series-by-id`](../models/polymarket/series-by-id.md)<br>Polymarket Series by ID | `id` | 0.00044 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=polymarket%2Fseries-by-id) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=polymarket%2Fseries-by-id) |
| [`polymarket/sports`](../models/polymarket/sports.md)<br>Polymarket Sports Metadata | — | 0.00044 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=polymarket%2Fsports) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=polymarket%2Fsports) |
| [`polymarket/sports-market-types`](../models/polymarket/sports-market-types.md)<br>Polymarket Sports Market Types | — | 0.00044 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=polymarket%2Fsports-market-types) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=polymarket%2Fsports-market-types) |
| [`polymarket/tags`](../models/polymarket/tags.md)<br>Polymarket Tags | — | 0.00044 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=polymarket%2Ftags) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=polymarket%2Ftags) |

<a name="quota-reddit"></a>

## Reddit

[All Reddit endpoints](../platforms/reddit.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Reddit%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=Reddit%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`reddit/app/dynamic-search`](../models/reddit/app/dynamic-search.md)<br>Reddit App Dynamic Search Results | `query` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=reddit%2Fapp%2Fdynamic-search) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=reddit%2Fapp%2Fdynamic-search) |
| [`reddit/app/post-comments`](../models/reddit/app/post-comments.md)<br>Reddit App Post Comments | `post_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=reddit%2Fapp%2Fpost-comments) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=reddit%2Fapp%2Fpost-comments) |

<a name="quota-semrush"></a>

## Semrush

[All Semrush endpoints](../platforms/semrush.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Semrush%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=Semrush%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`semrush/domain-overview`](../models/semrush/domain-overview.md)<br>Semrush Domain Overview | `domain`, `database` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=semrush%2Fdomain-overview) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=semrush%2Fdomain-overview) |
| [`semrush/keyword-overview`](../models/semrush/keyword-overview.md)<br>Semrush Keyword Overview | `phrase`, `database` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=semrush%2Fkeyword-overview) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=semrush%2Fkeyword-overview) |

<a name="quota-telegram"></a>

## Telegram

[All Telegram endpoints](../platforms/telegram.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Telegram%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=Telegram%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`telegram/web/channel-posts`](../models/telegram/web/channel-posts.md)<br>Telegram Channel Posts | `channel` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=telegram%2Fweb%2Fchannel-posts) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=telegram%2Fweb%2Fchannel-posts) |
| [`telegram/web/post-comments`](../models/telegram/web/post-comments.md)<br>Telegram Post Comments | `channel`, `post_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=telegram%2Fweb%2Fpost-comments) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=telegram%2Fweb%2Fpost-comments) |

<a name="quota-threads"></a>

## Threads

[All Threads endpoints](../platforms/threads.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Threads%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=Threads%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`threads/web/search-recent`](../models/threads/web/search-recent.md)<br>Threads Recent Content Search | `query` | 0.002 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=threads%2Fweb%2Fsearch-recent) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=threads%2Fweb%2Fsearch-recent) |
| [`threads/web/user-info`](../models/threads/web/user-info.md)<br>Threads User Profile | `username` | 0.002 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=threads%2Fweb%2Fuser-info) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=threads%2Fweb%2Fuser-info) |
| [`threads/web/user-info-by-id`](../models/threads/web/user-info-by-id.md)<br>Threads User Info by ID | `user_id` | 0.002 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=threads%2Fweb%2Fuser-info-by-id) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=threads%2Fweb%2Fuser-info-by-id) |
| [`threads/web/user-posts`](../models/threads/web/user-posts.md)<br>Threads User Posts | `user_id` | 0.002 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=threads%2Fweb%2Fuser-posts) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=threads%2Fweb%2Fuser-posts) |

<a name="quota-tiktok"></a>

## TikTok

[All TikTok endpoints](../platforms/tiktok.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=TikTok%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=TikTok%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`tiktok/ads/trends-hashtag-list`](../models/tiktok/ads/trends-hashtag-list.md)<br>TikTok Trending Hashtags | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fads%2Ftrends-hashtag-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fads%2Ftrends-hashtag-list) |
| [`tiktok/analytics/video-metrics`](../models/tiktok/analytics/video-metrics.md)<br>TikTok Video Metrics | `item_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fanalytics%2Fvideo-metrics) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fanalytics%2Fvideo-metrics) |
| [`tiktok/app-v3/creator-search-insights`](../models/tiktok/app-v3/creator-search-insights.md)<br>TikTok Creator Search Insights | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fapp-v3%2Fcreator-search-insights) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fapp-v3%2Fcreator-search-insights) |
| [`tiktok/app-v3/creator-search-insights-detail`](../models/tiktok/app-v3/creator-search-insights-detail.md)<br>TikTok Creator Search Insights Detail | `query_id_str` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fapp-v3%2Fcreator-search-insights-detail) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fapp-v3%2Fcreator-search-insights-detail) |
| [`tiktok/app-v3/creator-search-insights-videos`](../models/tiktok/app-v3/creator-search-insights-videos.md)<br>TikTok Creator Search Insights Videos | `keyword` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fapp-v3%2Fcreator-search-insights-videos) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fapp-v3%2Fcreator-search-insights-videos) |
| [`tiktok/app-v3/general-search-result`](../models/tiktok/app-v3/general-search-result.md)<br>TikTok General Search | `keyword` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fapp-v3%2Fgeneral-search-result) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fapp-v3%2Fgeneral-search-result) |
| [`tiktok/app-v3/hashtag-search-result`](../models/tiktok/app-v3/hashtag-search-result.md)<br>TikTok Hashtag Search Results | `keyword` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fapp-v3%2Fhashtag-search-result) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fapp-v3%2Fhashtag-search-result) |
| [`tiktok/app-v3/hashtag-video-list`](../models/tiktok/app-v3/hashtag-video-list.md)<br>TikTok Hashtag Video List | `ch_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fapp-v3%2Fhashtag-video-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fapp-v3%2Fhashtag-video-list) |
| [`tiktok/app-v3/live-daily-rank`](../models/tiktok/app-v3/live-daily-rank.md)<br>TikTok LIVE Ranking | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fapp-v3%2Flive-daily-rank) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fapp-v3%2Flive-daily-rank) |
| [`tiktok/app-v3/live-room-product-list`](../models/tiktok/app-v3/live-room-product-list.md)<br>TikTok Livestream Room Product List | `author_id`, `room_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fapp-v3%2Flive-room-product-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fapp-v3%2Flive-room-product-list) |
| [`tiktok/app-v3/music-video-list`](../models/tiktok/app-v3/music-video-list.md)<br>TikTok Music Video List | `music_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fapp-v3%2Fmusic-video-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fapp-v3%2Fmusic-video-list) |
| [`tiktok/app-v3/user-follower-list`](../models/tiktok/app-v3/user-follower-list.md)<br>TikTok User Follower List | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fapp-v3%2Fuser-follower-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fapp-v3%2Fuser-follower-list) |
| [`tiktok/app-v3/user-following-list`](../models/tiktok/app-v3/user-following-list.md)<br>TikTok User Following List | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fapp-v3%2Fuser-following-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fapp-v3%2Fuser-following-list) |
| [`tiktok/app-v3/user-post-videos`](../models/tiktok/app-v3/user-post-videos.md)<br>TikTok User Videos (App V3) | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fapp-v3%2Fuser-post-videos) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fapp-v3%2Fuser-post-videos) |
| [`tiktok/app-v3/user-post-videos-v2`](../models/tiktok/app-v3/user-post-videos-v2.md)<br>TikTok User Videos (App V3, V2) | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fapp-v3%2Fuser-post-videos-v2) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fapp-v3%2Fuser-post-videos-v2) |
| [`tiktok/app-v3/user-profile`](../models/tiktok/app-v3/user-profile.md)<br>TikTok User Profile Details | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fapp-v3%2Fuser-profile) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fapp-v3%2Fuser-profile) |
| [`tiktok/app-v3/video-comments`](../models/tiktok/app-v3/video-comments.md)<br>TikTok Video Comments (App V3) | `aweme_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fapp-v3%2Fvideo-comments) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fapp-v3%2Fvideo-comments) |
| [`tiktok/shop-web/product-detail-v2`](../models/tiktok/shop-web/product-detail-v2.md)<br>TikTok Shop Product Details (V2) | `product_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fshop-web%2Fproduct-detail-v2) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fshop-web%2Fproduct-detail-v2) |
| [`tiktok/shop-web/product-id-by-share-link`](../models/tiktok/shop-web/product-id-by-share-link.md)<br>TikTok Shop Product ID by Share Link | `share_link` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fshop-web%2Fproduct-id-by-share-link) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fshop-web%2Fproduct-id-by-share-link) |
| [`tiktok/shop-web/search-products-list`](../models/tiktok/shop-web/search-products-list.md)<br>TikTok Shop Product Search | `search_word` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fshop-web%2Fsearch-products-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fshop-web%2Fsearch-products-list) |
| [`tiktok/shop-web/search-products-list-v2`](../models/tiktok/shop-web/search-products-list-v2.md)<br>TikTok Shop Product Search (V2) | `search_word` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fshop-web%2Fsearch-products-list-v2) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fshop-web%2Fsearch-products-list-v2) |
| [`tiktok/web/live-room-id`](../models/tiktok/web/live-room-id.md)<br>TikTok Room ID Resolver | `live_room_url` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fweb%2Flive-room-id) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fweb%2Flive-room-id) |
| [`tiktok/web/post-detail`](../models/tiktok/web/post-detail.md)<br>TikTok Video Detail | `itemId` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fweb%2Fpost-detail) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fweb%2Fpost-detail) |
| [`tiktok/web/search-photo`](../models/tiktok/web/search-photo.md)<br>TikTok Photo Search | `keyword` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fweb%2Fsearch-photo) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fweb%2Fsearch-photo) |
| [`tiktok/web/user-post`](../models/tiktok/web/user-post.md)<br>TikTok User Posts | `secUid` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fweb%2Fuser-post) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fweb%2Fuser-post) |
| [`tiktok/web/user-profile`](../models/tiktok/web/user-profile.md)<br>TikTok User Profile | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fweb%2Fuser-profile) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fweb%2Fuser-profile) |
| [`tiktok/web/user-repost`](../models/tiktok/web/user-repost.md)<br>TikTok User Reposts | `secUid` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fweb%2Fuser-repost) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fweb%2Fuser-repost) |

<a name="quota-toutiao"></a>

## Toutiao

[All Toutiao endpoints](../platforms/toutiao.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Toutiao%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=Toutiao%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`toutiao/app/user-info`](../models/toutiao/app/user-info.md)<br>Toutiao User Profile | `user_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=toutiao%2Fapp%2Fuser-info) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=toutiao%2Fapp%2Fuser-info) |
| [`toutiao/app/video-info`](../models/toutiao/app/video-info.md)<br>Toutiao Video Information | `group_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=toutiao%2Fapp%2Fvideo-info) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=toutiao%2Fapp%2Fvideo-info) |

<a name="quota-twitter"></a>

## Twitter

[All Twitter endpoints](../platforms/twitter.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Twitter%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=Twitter%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`twitter/web/retweet-user-list`](../models/twitter/web/retweet-user-list.md)<br>Twitter (X) Retweet User List | `tweet_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=twitter%2Fweb%2Fretweet-user-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=twitter%2Fweb%2Fretweet-user-list) |
| [`twitter/web/search-timeline`](../models/twitter/web/search-timeline.md)<br>Twitter (X) Search | `keyword` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=twitter%2Fweb%2Fsearch-timeline) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=twitter%2Fweb%2Fsearch-timeline) |
| [`twitter/web/trending`](../models/twitter/web/trending.md)<br>Twitter (X) Trending Topics | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=twitter%2Fweb%2Ftrending) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=twitter%2Fweb%2Ftrending) |
| [`twitter/web/tweet-detail`](../models/twitter/web/tweet-detail.md)<br>Twitter Tweet Detail | `tweet_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=twitter%2Fweb%2Ftweet-detail) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=twitter%2Fweb%2Ftweet-detail) |
| [`twitter/web/user-post-tweet`](../models/twitter/web/user-post-tweet.md)<br>Twitter (X) User Posts | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=twitter%2Fweb%2Fuser-post-tweet) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=twitter%2Fweb%2Fuser-post-tweet) |
| [`twitter/web/user-profile`](../models/twitter/web/user-profile.md)<br>Twitter (X) User Profile | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=twitter%2Fweb%2Fuser-profile) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=twitter%2Fweb%2Fuser-profile) |

<a name="quota-weibo"></a>

## Weibo

[All Weibo endpoints](../platforms/weibo.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Weibo%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=Weibo%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`weibo/app/hot-search`](../models/weibo/app/hot-search.md)<br>Weibo Hot Search Rankings | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=weibo%2Fapp%2Fhot-search) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=weibo%2Fapp%2Fhot-search) |
| [`weibo/app/status-detail`](../models/weibo/app/status-detail.md)<br>Weibo Post Detail (App) | `status_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=weibo%2Fapp%2Fstatus-detail) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=weibo%2Fapp%2Fstatus-detail) |
| [`weibo/app/status-likes`](../models/weibo/app/status-likes.md)<br>Weibo Post Likes | `status_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=weibo%2Fapp%2Fstatus-likes) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=weibo%2Fapp%2Fstatus-likes) |
| [`weibo/app/user-timeline`](../models/weibo/app/user-timeline.md)<br>Weibo User Timeline | `uid` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=weibo%2Fapp%2Fuser-timeline) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=weibo%2Fapp%2Fuser-timeline) |
| [`weibo/app/video-detail`](../models/weibo/app/video-detail.md)<br>Weibo Video Detail | `mid` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=weibo%2Fapp%2Fvideo-detail) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=weibo%2Fapp%2Fvideo-detail) |
| [`weibo/web-v2/advanced-search`](../models/weibo/web-v2/advanced-search.md)<br>Weibo Advanced Search | `q` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=weibo%2Fweb-v2%2Fadvanced-search) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=weibo%2Fweb-v2%2Fadvanced-search) |
| [`weibo/web-v2/hot-search`](../models/weibo/web-v2/hot-search.md)<br>Weibo Real-Time Hot Search | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=weibo%2Fweb-v2%2Fhot-search) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=weibo%2Fweb-v2%2Fhot-search) |
| [`weibo/web-v2/hot-search-summary`](../models/weibo/web-v2/hot-search-summary.md)<br>Weibo Hot Search List | — | 0.0015 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=weibo%2Fweb-v2%2Fhot-search-summary) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=weibo%2Fweb-v2%2Fhot-search-summary) |
| [`weibo/web-v2/post-comments`](../models/weibo/web-v2/post-comments.md)<br>Weibo Post Comments | `id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=weibo%2Fweb-v2%2Fpost-comments) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=weibo%2Fweb-v2%2Fpost-comments) |
| [`weibo/web-v2/post-detail`](../models/weibo/web-v2/post-detail.md)<br>Weibo Post Detail | `id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=weibo%2Fweb-v2%2Fpost-detail) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=weibo%2Fweb-v2%2Fpost-detail) |
| [`weibo/web-v2/post-sub-comments`](../models/weibo/web-v2/post-sub-comments.md)<br>Weibo Post Sub-Comments | `id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=weibo%2Fweb-v2%2Fpost-sub-comments) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=weibo%2Fweb-v2%2Fpost-sub-comments) |
| [`weibo/web-v2/realtime-search`](../models/weibo/web-v2/realtime-search.md)<br>Weibo Real-Time Search | `query` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=weibo%2Fweb-v2%2Frealtime-search) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=weibo%2Fweb-v2%2Frealtime-search) |
| [`weibo/web-v2/search-user-posts`](../models/weibo/web-v2/search-user-posts.md)<br>Weibo User Post Search | `uid` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=weibo%2Fweb-v2%2Fsearch-user-posts) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=weibo%2Fweb-v2%2Fsearch-user-posts) |
| [`weibo/web-v2/user-info`](../models/weibo/web-v2/user-info.md)<br>Weibo User Profile Details (Web V2) | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=weibo%2Fweb-v2%2Fuser-info) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=weibo%2Fweb-v2%2Fuser-info) |
| [`weibo/web-v2/user-posts`](../models/weibo/web-v2/user-posts.md)<br>Weibo User Posts | `uid` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=weibo%2Fweb-v2%2Fuser-posts) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=weibo%2Fweb-v2%2Fuser-posts) |

<a name="quota-xigua"></a>

## Xigua

[All Xigua endpoints](../platforms/xigua.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Xigua%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=Xigua%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`xigua/app-v2/search-video`](../models/xigua/app-v2/search-video.md)<br>Xigua Video Search | `keyword` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=xigua%2Fapp-v2%2Fsearch-video) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=xigua%2Fapp-v2%2Fsearch-video) |

<a name="quota-yelp"></a>

## Yelp

[All Yelp endpoints](../platforms/yelp.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Yelp%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=Yelp%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`yelp/search`](../models/yelp/search.md)<br>Yelp Business Search | `find_loc` | 0.00015 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=yelp%2Fsearch) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=yelp%2Fsearch) |

<a name="quota-youtube"></a>

## YouTube

[All YouTube endpoints](../platforms/youtube.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=YouTube%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=YouTube%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`youtube/web-v2/channel-shorts`](../models/youtube/web-v2/channel-shorts.md)<br>YouTube Channel Shorts | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=youtube%2Fweb-v2%2Fchannel-shorts) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=youtube%2Fweb-v2%2Fchannel-shorts) |
| [`youtube/web-v2/channel-videos`](../models/youtube/web-v2/channel-videos.md)<br>YouTube Channel Videos | `channel_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=youtube%2Fweb-v2%2Fchannel-videos) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=youtube%2Fweb-v2%2Fchannel-videos) |
| [`youtube/web-v2/search-channels`](../models/youtube/web-v2/search-channels.md)<br>YouTube Channel Search | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=youtube%2Fweb-v2%2Fsearch-channels) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=youtube%2Fweb-v2%2Fsearch-channels) |
| [`youtube/web-v2/search-suggestions`](../models/youtube/web-v2/search-suggestions.md)<br>YouTube Autocomplete Suggestions | `keyword` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=youtube%2Fweb-v2%2Fsearch-suggestions) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=youtube%2Fweb-v2%2Fsearch-suggestions) |
| [`youtube/web-v2/shorts-search-v2`](../models/youtube/web-v2/shorts-search-v2.md)<br>YouTube Shorts Search (V2) | — | 0.002 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=youtube%2Fweb-v2%2Fshorts-search-v2) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=youtube%2Fweb-v2%2Fshorts-search-v2) |
| [`youtube/web-v2/signed-stream-url`](../models/youtube/web-v2/signed-stream-url.md)<br>YouTube Signed Video Stream URL | `itag` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=youtube%2Fweb-v2%2Fsigned-stream-url) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=youtube%2Fweb-v2%2Fsigned-stream-url) |
| [`youtube/web-v2/video-info`](../models/youtube/web-v2/video-info.md)<br>YouTube Video Information | `video_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=youtube%2Fweb-v2%2Fvideo-info) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=youtube%2Fweb-v2%2Fvideo-info) |
| [`youtube/web-v2/video-info-v2`](../models/youtube/web-v2/video-info-v2.md)<br>YouTube Video Information (V2) | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=youtube%2Fweb-v2%2Fvideo-info-v2) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=youtube%2Fweb-v2%2Fvideo-info-v2) |
| [`youtube/web-v2/video-streams`](../models/youtube/web-v2/video-streams.md)<br>YouTube Video Streams | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=youtube%2Fweb-v2%2Fvideo-streams) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=youtube%2Fweb-v2%2Fvideo-streams) |
| [`youtube/web/channel-info`](../models/youtube/web/channel-info.md)<br>YouTube Channel Information | `channel_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=youtube%2Fweb%2Fchannel-info) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=youtube%2Fweb%2Fchannel-info) |
| [`youtube/web/search-video`](../models/youtube/web/search-video.md)<br>YouTube Video Search | `search_query` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=youtube%2Fweb%2Fsearch-video) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=youtube%2Fweb%2Fsearch-video) |

<a name="quota-zhihu"></a>

## Zhihu

[All Zhihu endpoints](../platforms/zhihu.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Zhihu%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=Zhihu%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`zhihu/web/answer-detail`](../models/zhihu/web/answer-detail.md)<br>Zhihu Answer Details | `answer_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=zhihu%2Fweb%2Fanswer-detail) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=zhihu%2Fweb%2Fanswer-detail) |
| [`zhihu/web/article-search-v3`](../models/zhihu/web/article-search-v3.md)<br>Zhihu Article Search | `keyword` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=zhihu%2Fweb%2Farticle-search-v3) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=zhihu%2Fweb%2Farticle-search-v3) |
| [`zhihu/web/column-article-detail`](../models/zhihu/web/column-article-detail.md)<br>Zhihu Column Article Detail | `article_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=zhihu%2Fweb%2Fcolumn-article-detail) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=zhihu%2Fweb%2Fcolumn-article-detail) |
| [`zhihu/web/column-articles`](../models/zhihu/web/column-articles.md)<br>Zhihu Column Articles | `column_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=zhihu%2Fweb%2Fcolumn-articles) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=zhihu%2Fweb%2Fcolumn-articles) |
| [`zhihu/web/hot-list`](../models/zhihu/web/hot-list.md)<br>Zhihu Hot List | — | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=zhihu%2Fweb%2Fhot-list) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=zhihu%2Fweb%2Fhot-list) |
| [`zhihu/web/question-answers`](../models/zhihu/web/question-answers.md)<br>Zhihu Question Answers | `question_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=zhihu%2Fweb%2Fquestion-answers) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=zhihu%2Fweb%2Fquestion-answers) |
| [`zhihu/web/question-detail`](../models/zhihu/web/question-detail.md)<br>Zhihu Question Detail | `question_id` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=zhihu%2Fweb%2Fquestion-detail) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=zhihu%2Fweb%2Fquestion-detail) |
| [`zhihu/web/salt-search-v3`](../models/zhihu/web/salt-search-v3.md)<br>Zhihu Salt Content Search | `keyword` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=zhihu%2Fweb%2Fsalt-search-v3) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=zhihu%2Fweb%2Fsalt-search-v3) |
| [`zhihu/web/search-suggest`](../models/zhihu/web/search-suggest.md)<br>Zhihu Keyword Search Suggestions | `keyword` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=zhihu%2Fweb%2Fsearch-suggest) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=zhihu%2Fweb%2Fsearch-suggest) |
| [`zhihu/web/topic-search-v3`](../models/zhihu/web/topic-search-v3.md)<br>Zhihu Topic Search (V3) | `keyword` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=zhihu%2Fweb%2Ftopic-search-v3) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=zhihu%2Fweb%2Ftopic-search-v3) |
| [`zhihu/web/user-answers`](../models/zhihu/web/user-answers.md)<br>Zhihu User Answers | `user_url_token` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=zhihu%2Fweb%2Fuser-answers) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=zhihu%2Fweb%2Fuser-answers) |
| [`zhihu/web/user-follow-topics`](../models/zhihu/web/user-follow-topics.md)<br>Zhihu User Followed Topics | `user_url_token` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=zhihu%2Fweb%2Fuser-follow-topics) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=zhihu%2Fweb%2Fuser-follow-topics) |
| [`zhihu/web/user-search-v3`](../models/zhihu/web/user-search-v3.md)<br>Zhihu User Search | `keyword` | 0.001 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=zhihu%2Fweb%2Fuser-search-v3) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=zhihu%2Fweb%2Fuser-search-v3) |

<a name="quota-zillow"></a>

## Zillow

[All Zillow endpoints](../platforms/zillow.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Zillow%20free%20API) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=Zillow%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`zillow/agent-profile`](../models/zillow/agent-profile.md)<br>Zillow Agent Profile | `url` | 0.0008 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=zillow%2Fagent-profile) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=zillow%2Fagent-profile) |
| [`zillow/property-details`](../models/zillow/property-details.md)<br>Zillow Property Details | `url` | 0.0008 · [Check quota](https://sandbaseai.github.io/cli/api-quota/?model=zillow%2Fproperty-details) · [查额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=zillow%2Fproperty-details) |
