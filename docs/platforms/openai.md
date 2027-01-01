# OpenAI models and data APIs on SandBase · Pricing and examples

36 models · 9 data APIs

Choose a category, then open an ID for pricing, inputs and code examples.

- [Data APIs (9)](#data-apis)
- [Language models (24)](#language-models)
- [Image models (10)](#image-models)
- [Embedding models (1)](#embedding-models)
- [Audio models (1)](#audio-models)
- [Quick start](#quick-start)

[Search OpenAI in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22OpenAI%22) · Add keywords or filter by type and price. No API key required.

## Data APIs

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`developers-openai/changelog`](../models/developers-openai/changelog.md) | To see what changed in the OpenAI API recently, or when a model or feature was released. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=developers-openai%2Fchangelog#inspect) |
| [`developers-openai/get-api-endpoint`](../models/developers-openai/get-api-endpoint.md) | To look up the parameters and response schema of an OpenAI API endpoint. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=developers-openai%2Fget-api-endpoint#inspect) |
| [`developers-openai/get-model`](../models/developers-openai/get-model.md) | To check a model's context window, price, cutoff, endpoints or rate limits from OpenAI's own docs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=developers-openai%2Fget-model#inspect) |
| [`developers-openai/get-page`](../models/developers-openai/get-page.md) | To read or quote an official OpenAI guide, reference or cookbook page, or just one section of it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=developers-openai%2Fget-page#inspect) |
| [`developers-openai/list-models`](../models/developers-openai/list-models.md) | To see which OpenAI models exist, find a model ID, or pick a recommended model before calling get_model. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=developers-openai%2Flist-models#inspect) |
| [`developers-openai/model-deprecations`](../models/developers-openai/model-deprecations.md) | To check whether an OpenAI model or endpoint is deprecated, when it shuts down and what replaces it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=developers-openai%2Fmodel-deprecations#inspect) |
| [`developers-openai/model-pricing`](../models/developers-openai/model-pricing.md) | To compare OpenAI model prices or get the official per-token price of a model in a given processing tier. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=developers-openai%2Fmodel-pricing#inspect) |
| [`developers-openai/search-docs`](../models/developers-openai/search-docs.md) | To find which OpenAI docs page or section answers a question before reading it with get_page. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=developers-openai%2Fsearch-docs#inspect) |
| [`openai/moderations`](../models/openai/moderations.md) | Classifies text and images for potentially harmful content with OpenAI's omni-moderation model. Returns a flag, per-category results and… | [free](https://sandbaseai.github.io/cli/?model=openai%2Fmoderations#inspect) |

## Language models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`openai/gpt-4.1`](../models/openai/gpt-4.1.md) | GPT-4.1 is OpenAI's flagship non-reasoning model in the GPT-4.1 series, released in April 2025 alongside GPT-4.1 mini and nano, with text… | [$2 input / $8 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-4.1#inspect) |
| [`openai/gpt-4.1-mini`](../models/openai/gpt-4.1-mini.md) | GPT-4.1 mini is the smaller, faster tier of OpenAI's GPT-4.1 series, released in April 2025 as a non-reasoning model that accepts text and… | [$0.4 input / $1.6 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-4.1-mini#inspect) |
| [`openai/gpt-4o`](../models/openai/gpt-4o.md) | GPT-4o ("o" for "omni") is OpenAI's versatile, high-intelligence GPT model released in May 2024, accepting text and image input and… | [$2.5 input / $10 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-4o#inspect) |
| [`openai/gpt-4o-mini`](../models/openai/gpt-4o-mini.md) | GPT-4o mini is OpenAI's small, fast model from the GPT-4o family, released in July 2024 with text and image input and text output,… | [$0.15 input / $0.6 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-4o-mini#inspect) |
| [`openai/gpt-5.1`](../models/openai/gpt-5.1.md) | GPT-5.1 is OpenAI's GPT-5 series flagship released in November 2025 for coding and agentic tasks, with text and image input and text… | [$1.25 input / $10 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-5.1#inspect) |
| [`openai/gpt-5.2`](../models/openai/gpt-5.2.md) | GPT-5.2 is OpenAI's GPT-5 series flagship released in December 2025, positioned by OpenAI for complex professional work and long-running… | [$1.75 input / $14 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-5.2#inspect) |
| [`openai/gpt-5.4`](../models/openai/gpt-5.4.md) | GPT-5.4 is OpenAI's flagship GPT-5.4 reasoning model for complex professional work, released in March 2026 with text and image input, text… | [$2.5 input / $15 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-5.4#inspect) |
| [`openai/gpt-5.4-mini`](../models/openai/gpt-5.4-mini.md) | GPT-5.4 mini is the smaller, faster tier of OpenAI's GPT-5.4 family, released in March 2026 with text and image input and text output.… | [$0.75 input / $4.5 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-5.4-mini#inspect) |
| [`openai/gpt-5.5`](../models/openai/gpt-5.5.md) | GPT-5.5 is an OpenAI flagship reasoning model with text and image input, made available in the API in April 2026 and described by OpenAI… | [$5 input / $30 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-5.5#inspect) |
| [`openai/gpt-5.6-luna`](../models/openai/gpt-5.6-luna.md) | GPT-5.6 Luna is the smallest, fastest tier of OpenAI's GPT-5.6 reasoning family, with text and image input; OpenAI says it roughly… | [$0.2 input / $1.2 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-5.6-luna#inspect) |
| [`openai/gpt-5.6-sol`](../models/openai/gpt-5.6-sol.md) | GPT-5.6 Sol is the flagship tier of OpenAI's GPT-5.6 reasoning family, accepting text and image input; OpenAI says it roughly corresponds… | [$5 input / $30 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-5.6-sol#inspect) |
| [`openai/gpt-5.6-terra`](../models/openai/gpt-5.6-terra.md) | GPT-5.6 Terra is the middle tier of OpenAI's GPT-5.6 reasoning family, with text and image input, and is described by OpenAI as a balanced… | [$2 input / $12 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-5.6-terra#inspect) |
| [`openai/gpt-6-astra`](../models/openai/gpt-6-astra.md) | GPT-6 Astra is OpenAI's flagship GPT-6 reasoning model, described by OpenAI as its most capable model for the most demanding work, with… | [$10 input / $50 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-6-astra#inspect) |
| [`openai/gpt-6-luna`](../models/openai/gpt-6-luna.md) | GPT-6 Luna is the smallest, fastest tier of OpenAI's GPT-6 reasoning family, described by OpenAI as its most efficient model for focused,… | [$0.1 input / $0.5 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-6-luna#inspect) |
| [`openai/gpt-6-sol`](../models/openai/gpt-6-sol.md) | GPT-6 Sol is the middle tier of OpenAI's GPT-6 reasoning family, released in September 2026 alongside GPT-6 Luna and built, according to… | [$2 input / $10 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-6-sol#inspect) |
| [`openai/gpt-6.1-sol`](../models/openai/gpt-6.1-sol.md) | GPT-6.1 Sol is OpenAI's upgrade to GPT-6 Sol, introduced at DevDay 2026 and positioned between GPT-6 Astra and GPT-6 Luna, with text and… | [$2 input / $10 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-6.1-sol#inspect) |
| [`openai/gpt-6.1-terra`](../models/openai/gpt-6.1-terra.md) | GPT-6.1 Terra is the middle tier of OpenAI's GPT-6.1 family and the replacement for GPT-5.6 Terra, with text and image input. OpenAI… | [$1 input / $5 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-6.1-terra#inspect) |
| [`openai/gpt-6.1-terra-pro`](../models/openai/gpt-6.1-terra-pro.md) | GPT-6.1 Terra Pro is the same GPT-6.1 Terra model, the balanced middle tier of OpenAI's GPT-6.1 family, served in OpenAI's pro reasoning… | [$1 input / $5 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-6.1-terra-pro#inspect) |
| [`openai/gpt-6.2-astra`](../models/openai/gpt-6.2-astra.md) | GPT-6.2 Astra is the flagship model of OpenAI's GPT-6.2 series, built for the hardest projects, with text, image and file input and a… | [$8 input / $40 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-6.2-astra#inspect) |
| [`openai/gpt-6.2-astra-pro`](../models/openai/gpt-6.2-astra-pro.md) | GPT-6.2 Astra Pro is the same GPT-6.2 Astra model served in OpenAI's pro reasoning mode rather than as different weights. Pro mode spends… | [$8 input / $40 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-6.2-astra-pro#inspect) |
| [`openai/gpt-6.2-sol`](../models/openai/gpt-6.2-sol.md) | GPT-6.2 Sol is OpenAI's upgrade to GPT-6.1 Sol, positioned below the flagship GPT-6.2 Astra in the GPT-6.2 series, with text, image and… | [$2 input / $10 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-6.2-sol#inspect) |
| [`openai/gpt-6.2-sol-pro`](../models/openai/gpt-6.2-sol-pro.md) | GPT-6.2 Sol Pro is the same GPT-6.2 Sol model served in OpenAI's pro reasoning mode rather than as different weights. Pro mode spends more… | [$2 input / $10 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-6.2-sol-pro#inspect) |
| [`openai/gpt-6.3-astra`](../models/openai/gpt-6.3-astra.md) | GPT-6.3 Astra is the flagship model of OpenAI's GPT-6.3 series, built for the most demanding work, with text, image, file and audio input… | [$8 input / $40 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-6.3-astra#inspect) |
| [`openai/gpt-oss-120b`](../models/openai/gpt-oss-120b.md) | gpt-oss-120b is OpenAI's largest open-weight reasoning model, released in August 2025 under the Apache 2.0 license: a 117B-parameter… | [$0.039 input / $0.18 output per 1M tokens](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-oss-120b#inspect) |

## Image models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`openai/gpt-image-2`](../models/openai/gpt-image-2.md) | GPT Image 2, OpenAI's latest image model, is capable of making fine-grained, detailed edits to images. | [$0.01–$0.72 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-image-2#inspect) |
| [`openai/gpt-image-2.5-flare`](../models/openai/gpt-image-2.5-flare.md) | GPT Image 2.5 Flare is optimized for fast, high-quality image generation for everyday creative workflows. | [$0.01–$1 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-image-2.5-flare#inspect) |
| [`openai/gpt-image-2.5-flare/edit`](../models/openai/gpt-image-2.5-flare/edit.md) | GPT Image 2.5 Flare Edit is optimized for fast, high-quality image editing and multi-image composition. | [$0.025–$1.015 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-image-2.5-flare%2Fedit#inspect) |
| [`openai/gpt-image-2.5-sunburst`](../models/openai/gpt-image-2.5-sunburst.md) | GPT Image 2.5 Sunburst prioritizes visual fidelity and precision for complex image generation workflows. | [$0.01–$1 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-image-2.5-sunburst#inspect) |
| [`openai/gpt-image-2.5-sunburst/edit`](../models/openai/gpt-image-2.5-sunburst/edit.md) | GPT Image 2.5 Sunburst Edit prioritizes precision and visual fidelity for complex image editing workflows. | [$0.025–$1.015 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-image-2.5-sunburst%2Fedit#inspect) |
| [`openai/gpt-image-2.6-flare`](../models/openai/gpt-image-2.6-flare.md) | GPT Image 2.6 Flare is optimized for fast, high-quality image generation, with improved layout quality for posters, product imagery, and… | [$0.01–$0.27 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-image-2.6-flare#inspect) |
| [`openai/gpt-image-2.6-flare/edit`](../models/openai/gpt-image-2.6-flare/edit.md) | GPT Image 2.6 Flare Edit is optimized for fast, high-quality image editing and multi-image composition. | [$0.025–$0.285 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-image-2.6-flare%2Fedit#inspect) |
| [`openai/gpt-image-2.6-sunburst`](../models/openai/gpt-image-2.6-sunburst.md) | GPT Image 2.6 Sunburst prioritizes detail and precision for complex image generation workflows. | [$0.01–$0.27 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-image-2.6-sunburst#inspect) |
| [`openai/gpt-image-2.6-sunburst/edit`](../models/openai/gpt-image-2.6-sunburst/edit.md) | GPT Image 2.6 Sunburst Edit prioritizes precision and consistency across successive edits for complex image editing workflows. | [$0.025–$0.285 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-image-2.6-sunburst%2Fedit#inspect) |
| [`openai/gpt-image-2/edit`](../models/openai/gpt-image-2/edit.md) | GPT Image 2 Editing supports image editing and multi-image synthesis with high-quality results. | [$0.02–$0.73 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-image-2%2Fedit#inspect) |

## Embedding models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`openai/text-embedding-3-large`](../models/openai/text-embedding-3-large.md) | OpenAI text-embedding-3-large creates embeddings for semantic search, retrieval, clustering, and classification. | [$0.13 per 1M input tokens](https://sandbaseai.github.io/cli/?model=openai%2Ftext-embedding-3-large#inspect) |

## Audio models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`openai/wizper`](../models/openai/wizper.md) | Wizper is a fast Whisper v3 speech-to-text model. It transcribes audio or video in about 100 languages, or translates the speech into… | [$0.006 per call](https://sandbaseai.github.io/cli/?model=openai%2Fwizper#inspect) |

## Quick start

[Preview `developers-openai/changelog` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=developers-openai%2Fchangelog) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "developers-openai/changelog"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
