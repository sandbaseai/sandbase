# SandBase model and API catalog

8,569 models and APIs · 2027-01-02 UTC

Search by task or browse a range of IDs for parameters, prices and code examples.

[Search models and APIs](https://sandbaseai.github.io/cli/catalog/) · [搜索模型与 API](https://sandbaseai.github.io/cli/zh/catalog/) · [Browse by platform](platforms/README.md) · [Search offline](guides/offline-catalog.md)

[Check live pricing with the CLI](https://sandbaseai.github.io/cli/#inspect) · [查看实时价格与参数](https://sandbaseai.github.io/cli/zh/#inspect)

**Model IDs** · [3 ending in `:free`](https://sandbaseai.github.io/cli/catalog/#filters=free=1) · [查看带 `:free` 后缀的型号](https://sandbaseai.github.io/cli/zh/catalog/#filters=free=1)

**Data APIs** · [203 APIs share one daily quota per organization](browse/free-quota.md). Extra calls may be billed. [Check quota](https://sandbaseai.github.io/cli/api-quota/) · [查询组织每日共享额度](https://sandbaseai.github.io/cli/zh/api-quota/)，超额可能收费。

[Bing reverse image search](models/bing/reverse-image.md) · [Check the example offline without a key](https://sandbaseai.github.io/cli/sdk-offline/?model=bing%2Freverse-image#examples) · [离线检查必应以图搜图示例，无需密钥](https://sandbaseai.github.io/cli/zh/sdk-offline/?model=bing%2Freverse-image#examples)

| Browse by ID | Count | Search online | 中文搜索 |
| --- | ---: | --- | --- |
| [api](#api) | 7,678 | [Search data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) | [数据 API](https://sandbaseai.github.io/cli/zh/catalog/#filters=type=api) |
| [audio](#audio) | 171 | [Search audio models](https://sandbaseai.github.io/cli/catalog/#filters=type=audio) | [音频模型](https://sandbaseai.github.io/cli/zh/catalog/#filters=type=audio) |
| [embedding](#embedding) | 2 | [Search embedding models](https://sandbaseai.github.io/cli/catalog/#filters=type=embedding) | [嵌入模型](https://sandbaseai.github.io/cli/zh/catalog/#filters=type=embedding) |
| [image](#image) | 256 | [Search image models](https://sandbaseai.github.io/cli/catalog/#filters=type=image) | [图像模型](https://sandbaseai.github.io/cli/zh/catalog/#filters=type=image) |
| [llm](#llm) | 135 | [Search language models](https://sandbaseai.github.io/cli/catalog/#filters=type=llm) | [语言模型](https://sandbaseai.github.io/cli/zh/catalog/#filters=type=llm) |
| [video](#video) | 327 | [Search video models](https://sandbaseai.github.io/cli/catalog/#filters=type=video) | [视频模型](https://sandbaseai.github.io/cli/zh/catalog/#filters=type=video) |

[Compare text costs](https://sandbaseai.github.io/cli/text-cost/?input=1000&output=200#compare&catalog=2027-01-02T00%3A41%3A55Z) · [比较文本费用](https://sandbaseai.github.io/cli/zh/text-cost/?input=1000&output=200#compare&catalog=2027-01-02T00%3A41%3A55Z) · 1,000 input + 200 output tokens per request. Edit both counts in the calculator.

Filter language models by capability. Counts exclude upcoming listings.

[Reasoning (118)](https://sandbaseai.github.io/cli/catalog/#filters=q=reasoning%20models) · [Vision (111)](https://sandbaseai.github.io/cli/catalog/#filters=q=vision%20models) · [Tool calling (118)](https://sandbaseai.github.io/cli/catalog/#filters=q=tool%20calling) · [Structured output (117)](https://sandbaseai.github.io/cli/catalog/#filters=q=structured%20output) · [Audio input (19)](https://sandbaseai.github.io/cli/catalog/#filters=q=audio%20input%20models)

[推理 (118)](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=%E6%8E%A8%E7%90%86) · [视觉 (111)](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=%E8%A7%86%E8%A7%89) · [函数调用 (118)](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=%E5%87%BD%E6%95%B0%E8%B0%83%E7%94%A8) · [结构化输出 (117)](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=%E7%BB%93%E6%9E%84%E5%8C%96%E8%BE%93%E5%87%BA) · [音频输入 (19)](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=%E9%9F%B3%E9%A2%91%E8%BE%93%E5%85%A5)


## api

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call (1881 of 7678)](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

<details>
<summary>Browse APIs by category · 按用途浏览 API</summary>

| Category · 分类 | APIs | Platforms · 平台 |
| --- | ---: | ---: |
| [Social & content · 社媒与内容](platforms/README.md#category-social) | 2,270 | 109 |
| [Search, SEO & web data · 搜索、SEO 与网页数据](platforms/README.md#category-search) | 666 | 92 |
| [E-commerce, apps & reviews · 电商、应用与点评](platforms/README.md#category-commerce) | 1,045 | 196 |
| [Finance, crypto & markets · 金融、加密与市场](platforms/README.md#category-finance) | 845 | 96 |
| [Companies, people & jobs · 公司、人物与招聘](platforms/README.md#category-business) | 259 | 42 |
| [Travel, weather & listings · 出行、天气与本地信息](platforms/README.md#category-local) | 548 | 126 |
| [Public records, health & research · 公共记录、健康与研究](platforms/README.md#category-public) | 1,117 | 238 |
| [Developer tools & AI resources · 开发工具与 AI 资源](platforms/README.md#category-developer) | 533 | 106 |
| [Sports & esports · 体育与电竞](platforms/README.md#category-sports) | 183 | 19 |
| [Other data APIs · 其他数据 API](platforms/README.md#category-more) | 212 | 50 |

</details>

- [`1688/category/info` to `ahrefs/keywords-explorer-search-suggestions`](browse/api-1.md) (150)
- [`ahrefs/keywords-explorer-volume-by-country` to `amazon-com-mx/product`](browse/api-2.md) (150)
- [`amazon-com-mx/search` to `archlinux/get-news-article`](browse/api-3.md) (150)
- [`archlinux/get-package` to `banque-france-fr/get-series`](browse/api-4.md) (150)
- [`banque-france-fr/list-publications` to `bilibili/popular-weekly`](browse/api-5.md) (150)
- [`bilibili/ranking` to `brevets-patents-ic-gc-ca/search-patents`](browse/api-6.md) (150)
- [`brew-sh/get-cask` to `channel3-catalog/categories-all`](browse/api-7.md) (150)
- [`channel3-catalog/categories-details` to `claude-help/search-articles`](browse/api-8.md) (150)
- [`clevelandart/get-artwork` to `companiesmarketcap/list-top-companies`](browse/api-9.md) (150)
- [`company-data/brand-search` to `crypto-market/trending-tokens`](browse/api-10.md) (150)
- [`crypto-market/whale-transfers` to `dataforseo/v3/ai_optimization/chat_gpt/llm_responses/live`](browse/api-11.md) (150)
- [`dataforseo/v3/ai_optimization/chat_gpt/llm_scraper/live/advanced` to `dataforseo/v3/serp/youtube/video_info/live/advanced`](browse/api-12.md) (150)
- [`dataforseo/v3/serp/youtube/video_subtitles/live/advanced` to `dof-gob-mx/list-indicators`](browse/api-13.md) (150)
- [`doi/metadata` to `douyin/index/daren-great-user-fans-info`](browse/api-14.md) (150)
- [`douyin/index/daren-great-user-top-video` to `douyin/xingtu-v2/recommend-for-star-authors`](browse/api-15.md) (150)
- [`douyin/xingtu-v2/resource-list` to `economic-data/currencies`](browse/api-16.md) (150)
- [`economic-data/eu-dataset` to `eventbrite/popular-cities`](browse/api-17.md) (150)
- [`eventbrite/search` to `federalregister/suggested-searches`](browse/api-18.md) (150)
- [`federalreserve/calendar` to `flickr/multi-user-posts`](browse/api-19.md) (150)
- [`flickr/photo-detail` to `gazzettaufficiale-it/list-latest-acts`](browse/api-20.md) (150)
- [`geckoterminal/list-dexes` to `golfnow/facility-day-summaries`](browse/api-21.md) (150)
- [`golfnow/facility-tee-times` to `gov-pl/list-ministries`](browse/api-22.md) (150)
- [`gov-pl/search` to `hongguo/danmaku-stats`](browse/api-23.md) (150)
- [`hongguo/episode-comments` to `influencers-club/creators-connected-socials`](browse/api-24.md) (150)
- [`influencers-club/creators-enrich-analytics` to `instagram/v3/user-followers`](browse/api-25.md) (150)
- [`instagram/v3/user-following` to `kalshi/candlesticks`](browse/api-26.md) (150)
- [`kalshi/category-tags` to `laws-lois-justice-gc-ca/get-page`](browse/api-27.md) (150)
- [`laws-lois-justice-gc-ca/get-provision` to `linktree/profile`](browse/api-28.md) (150)
- [`ll-thespacedevs/active-expeditions` to `medium/user-posts`](browse/api-29.md) (150)
- [`medium/user-search` to `nasdaq/market-indices`](browse/api-30.md) (150)
- [`nasdaq/mutual-fund-quote` to `nfl/news`](browse/api-31.md) (150)
- [`nfl/schedule` to `oecd/suggest`](browse/api-32.md) (150)
- [`ofac/entity` to `osf/search-nodes`](browse/api-33.md) (150)
- [`osf/search-preprints` to `patchstack/latest-advisories`](browse/api-34.md) (150)
- [`patchstack/product-vulnerabilities` to `poe2db-tw/list-patch-notes`](browse/api-35.md) (150)
- [`poe2db-tw/search-database` to `ptt/board-posts`](browse/api-36.md) (150)
- [`ptt/comments` to `reddit/app/user-trophies`](browse/api-37.md) (150)
- [`reddit/comment` to `sat-gob-mx/tramite`](browse/api-38.md) (150)
- [`savings/list-category-coupons` to `sephora/category-products`](browse/api-39.md) (150)
- [`sephora/get-product` to `soundcloud/search-playlists`](browse/api-40.md) (150)
- [`soundcloud/search-users` to `successfactors/search-jobs`](browse/api-41.md) (150)
- [`sunat-gob-pe/get-daily-exchange-rate` to `thomasnet/company`](browse/api-42.md) (150)
- [`thomasnet/search` to `tiktok/creator/video-associated-product-list`](browse/api-43.md) (150)
- [`tiktok/creator/video-audience-stats` to `trader-joes/search`](browse/api-44.md) (150)
- [`tradera/categories` to `twitter/web/user-media`](browse/api-45.md) (150)
- [`twitter/web/user-post-tweet` to `vast/search-docs`](browse/api-46.md) (150)
- [`vast/search-gpu-offers` to `wechat-channels/search-account`](browse/api-47.md) (150)
- [`wechat-channels/search-video` to `wikidata/find-by-external-id`](browse/api-48.md) (150)
- [`wikidata/fulltext-search` to `xiaohongshu/app-v2/product-reviews`](browse/api-49.md) (150)
- [`xiaohongshu/app-v2/search-groups` to `youtube/community-post`](browse/api-50.md) (150)
- [`youtube/followers` to `zillow/agent-profile`](browse/api-51.md) (150)
- [`zillow/agents` to `zumper/trend`](browse/api-52.md) (28)

## audio

[Search all audio models](https://sandbaseai.github.io/cli/catalog/#filters=type=audio) · [Compare USD per call (32 of 171)](https://sandbaseai.github.io/cli/catalog/#filters=type=audio&sort=call) · [Speech inputs and pricing](https://sandbaseai.github.io/cli/search/#speech) · [语音输入与查价示例](https://sandbaseai.github.io/cli/zh/search/#speech)

[Transcribe a recording or read text aloud](guides/media-selection.md) · [录音转文字与文字转语音](guides/media-selection.zh-CN.md)

- [`ace/ace-step` to `stability-ai/stable-audio/3/medium/base/text-to-audio`](browse/audio-1.md) (150)
- [`stability-ai/stable-audio/3/medium/text-to-audio` to `x-ai/grok-voice`](browse/audio-2.md) (21)

## embedding

[Search all embedding models](https://sandbaseai.github.io/cli/catalog/#filters=type=embedding) · [Compare USD per 1M input tokens](https://sandbaseai.github.io/cli/catalog/#filters=type=embedding&sort=input) · [Text embedding examples](https://sandbaseai.github.io/cli/search/#embeddings) · [文本向量示例](https://sandbaseai.github.io/cli/zh/search/#embeddings)

[Rank documents with embeddings](guides/semantic-search.md) · [用文本向量做语义检索](guides/semantic-search.zh-CN.md)

- [`alibaba/text-embedding-v4` to `openai/text-embedding-3-large`](browse/embedding-1.md) (2)

## image

[Search all image models](https://sandbaseai.github.io/cli/catalog/#filters=type=image) · [Only IDs ending in `:free`](https://sandbaseai.github.io/cli/catalog/#filters=type=image&free=1) · [Compare USD per call (72 of 256)](https://sandbaseai.github.io/cli/catalog/#filters=type=image&sort=call)

[Choose an image or video model](guides/media-selection.md) · [选择图片或视频模型](guides/media-selection.zh-CN.md)

- [`alibaba/qwen-image-2` to `midjourney/midjourney-v7/upscale`](browse/image-1.md) (150)
- [`midjourney/midjourney-v7/variation` to `z-image/turbo`](browse/image-2.md) (106)

## llm

[Search all language models](https://sandbaseai.github.io/cli/catalog/#filters=type=llm) · [Only IDs ending in `:free`](https://sandbaseai.github.io/cli/catalog/#filters=type=llm&free=1) · [Compare USD per 1M input tokens (133 of 135)](https://sandbaseai.github.io/cli/catalog/#filters=type=llm&sort=input) · [Compare USD per 1M output tokens (133 of 135)](https://sandbaseai.github.io/cli/catalog/#filters=type=llm&sort=output)

[Test a free DeepSeek chat request](guides/free-chat.md) · [测试 DeepSeek 免费聊天请求](guides/free-chat.zh-CN.md)

- [`alibaba/qwen3-32b` to `z-ai/glm-5.5`](browse/llm-1.md) (135)

## video

[Search all video models](https://sandbaseai.github.io/cli/catalog/#filters=type=video) · [Compare USD per call (3 of 327)](https://sandbaseai.github.io/cli/catalog/#filters=type=video&sort=call)

[Choose an image or video model](guides/media-selection.md) · [选择图片或视频模型](guides/media-selection.zh-CN.md)

- [`alibaba/flashvsr` to `kwaivgi/kling-video/o3/standard/image-to-video`](browse/video-1.md) (150)
- [`kwaivgi/kling-video/o3/standard/reference-to-video` to `vidu/q1/reference-to-video`](browse/video-2.md) (150)
- [`vidu/q1/start-end-to-video` to `x-ai/grok-imagine-video/video-extend`](browse/video-3.md) (27)
