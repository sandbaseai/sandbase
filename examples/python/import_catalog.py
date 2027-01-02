#!/usr/bin/env python3
"""Load the catalog the way an integrating platform would: list, filter, read schema and price.

    python import_catalog.py --type video
    python import_catalog.py --search "web search" --limit 5
    python import_catalog.py --search "Exa Search" --limit 1
    python import_catalog.py --show exa/search
"""
from __future__ import annotations

import argparse
import difflib
import gzip
import http.client
import json
import math
import re
import sys
import time
import urllib.parse
import urllib.request
import zlib
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
RAW_BASE = "https://raw.githubusercontent.com/sandbaseai/sandbase/main/"


TOOL_NAME = re.compile(r"sandbase_[a-z0-9]+(?:_[a-z0-9]+)*")


def tool_name(model_id):
    # Match the server's naming rule forwards. Reversing underscores loses punctuation.
    return "sandbase_" + re.sub(r"[^a-z0-9]+", "_", model_id.lower()).rstrip("_")


API_TASKS = {
    "搜索": ["search"],
    "评论": ["comment"],
    "视频评论": ["video comment", "video sub comment"],
    "评论回复": ["comment replies", "comment reply", "sub comment"],
    "评论热词": ["comment keywords", "comment tokens", "comment word list", "comment word cloud"],
    "用户资料": ["user profile", "user info"],
    "用户信息": ["user profile", "user info"],
    "笔记搜索": ["search note", "note search"],
    "搜索笔记": ["search note", "note search"],
    "笔记评论": ["note comment"],
    "笔记详情": ["note detail", "note id detail"],
    "视频详情": ["one video", "video detail", "video info", "single video"],
    "热搜": ["hot search", "trending"],
    "粉丝": ["follower", "fans"],
    "用户作品": ["user post", "user videos"]
}
QUOTA_TERMS = ("免费api", "免费接口", "免费额度", "免费配额", "免费额度api", "免费配额api", "免费api额度", "免费api配额")
PLATFORMS = {
    "今日头条": "toutiao", "头条": "toutiao", "皮皮虾": "pipixia", "西瓜视频": "xigua",
    "苹果商店": "app store", "苹果应用商店": "app store", "谷歌应用商店": "google play",
    "谷歌商店": "google play", "必应地图": "bing maps",
    "小红书": "xiaohongshu", "抖音": "douyin", "微博": "weibo", "知乎": "zhihu", "快手": "kuaishou",
    "哔哩哔哩": "bilibili", "b站": "bilibili", "油管": "youtube", "推特": "twitter",
}

PLATFORM_ALIASES = {**PLATFORMS, "谷歌": "google", "必应": "bing", "亚马逊": "amazon", "谷歌地图": "google maps"}

IMAGE_SOURCES = {"bing/reverse-image", "google/lens", "google/reverse-image", "yandex/reverse-image"}
PRODUCT_IMAGES = {
    "alibaba-com/image-search", "channel3/image-search", "1688/search/by-image",
    "1688/search/cross-border-by-image", "channel3-catalog/products-search-by-image",
}
IMAGE_LOOKUPS = IMAGE_SOURCES | PRODUCT_IMAGES | {"pinterest/image-search"}
LLM_CAPABILITIES = {
    "reasoning model": "reasoning", "reasoning models": "reasoning",
    "vision model": "vision", "vision models": "vision",
    "tool calling": "function_calling", "function calling": "function_calling",
    "structured output": "structured_output", "structured outputs": "structured_output",
    "audio input model": "audio_input", "audio input models": "audio_input",
    "推理": "reasoning", "推理模型": "reasoning", "深度推理": "reasoning",
    "视觉": "vision", "视觉模型": "vision", "图片理解": "vision",
    "函数调用": "function_calling", "工具调用": "function_calling",
    "结构化输出": "structured_output", "音频输入": "audio_input",
}
EMBEDDING_TASKS = (
    "向量", "向量模型", "文本向量", "文本向量化", "文本嵌入", "嵌入模型", "语义搜索", "语义检索",
    "embeddings", "text embedding", "text embeddings", "embedding model", "embedding models", "semantic search",
)
SHOPPING_TASKS = {
    "product-search": ("/search", "/search-products"),
    "product-details": ("/product", "/product-detail"),
    "product-reviews": ("/reviews", "/product-reviews"),
}

UPSCALE_TYPES = {
    noun + task: kind
    for noun, kind in (("图片", "image"), ("照片", "image"), ("图像", "image"), ("视频", "video"))
    for task in ("放大", "超分", "超分辨率", "变清晰", "画质增强", "画质修复", "提升清晰度", "提高分辨率")
}
for _medium in ("image", "photo", "video"):
    for _task in ("super resolution", "super-resolution", "upscaling", "upscaler", "enhancer"):
        UPSCALE_TYPES[f"{_medium} {_task}"] = "video" if _medium == "video" else "image"
    UPSCALE_TYPES[f"upscale {_medium}"] = "video" if _medium == "video" else "image"

MEDIA_CATEGORIES = {
    "图片": "image", "图像": "image", "图片模型": "image", "图像模型": "image",
    "视频": "video", "视频模型": "video", "音频": "audio", "音频模型": "audio"
}
FAMILIES = {
    "可灵": "kwaivgi/kling-", "快手可灵": "kwaivgi/kling-",
    "万相": "alibaba/wan/", "通义万相": "alibaba/wan/",
    "千问": "alibaba/qwen", "通义千问": "alibaba/qwen"
}
DATA_QUERIES = {
    "月相": "moon-phase", "月相查询": "moon-phase",
    "日出日落": "sun-moon-day", "日出时间": "sun-moon-day",
    "日落时间": "sun-moon-day", "地震": "earthquake",
    "地震查询": "earthquake", "空气质量": "air-quality",
    "空气质量指数": "air-quality", "天气预报": "weather-forecast",
    "汇率": "exchange-rate", "汇率查询": "exchange-rate",
    "货币换算": "convert-currency",
    "航班状态": "flight-status", "航班动态": "flight-status", "航班查询": "flight-status",
    "机票查询": "google-flights/search", "机票搜索": "google-flights/search",
    "地理编码": "geocode", "地址转经纬度": "geocode",
    "逆地理编码": "reverse-geocode", "经纬度转地址": "reverse-geocode",
    "邮编查询": "lookup-postal-code", "邮政编码查询": "lookup-postal-code",
    "谷歌翻译": "google/translate", "文本翻译": "google/translate",
}
TASK_ALIASES = {
    **DATA_QUERIES,
    **FAMILIES,
    **MEDIA_CATEGORIES,
    **dict.fromkeys(UPSCALE_TYPES, "upscaling"),
    **dict.fromkeys(EMBEDDING_TASKS, "embedding"),
    **LLM_CAPABILITIES,
    **{
        provider + task: target
        for provider, target in (("必应", "bing/reverse-image"), ("bing", "bing/reverse-image"),
                                 ("谷歌", "google/lens"), ("google", "google/lens"))
        for task in ("以图搜图", "识图", "反向搜图", "反向图片搜索", "反向图像搜索", "以图找图", "找相似图片", "识图搜索", "视觉搜索")
    },
    "网页全文": "exa/contents", "网页内容提取": "exa/contents", "提取网页正文": "exa/contents",
    "联网问答": "exa/answer", "网页问答": "exa/answer",
    "谷歌地图评论": "google-maps/reviews", "谷歌地图评价": "google-maps/reviews",
    "地图评论": "google-maps/reviews", "地图评价": "google-maps/reviews",
    "谷歌地图搜索": "google-maps/search", "谷歌地图": "google-maps/",
    "商品搜索": "product-search", "搜索商品": "product-search",
    "商品详情": "product-details", "商品评论": "product-reviews", "商品评价": "product-reviews",
    "亚马逊报价": "amazon/offers", "亚马逊商品报价": "amazon/offers",
    "跨平台商品搜索": "channel3/search", "跨平台搜商品": "channel3/search",
    "公众号文章搜索": "wechat-mp/article-search",
    "微信公众号文章搜索": "wechat-mp/article-search",
    "搜公众号文章": "wechat-mp/article-search",
    "微信搜文章": "wechat-search/search-article",
    "微信文章搜索": "wechat-search/search-article",
    "视频号搜索": "wechat-channels/search-video",
    "微信视频号搜索": "wechat-channels/search-video",
    "视频号视频搜索": "wechat-channels/search-video",
    "视频号账号搜索": "wechat-channels/search-account",
    "微信视频号账号搜索": "wechat-channels/search-account",
    "视频号评论": "wechat-channels/v2/video-comments",
    "微信视频号评论": "wechat-channels/v2/video-comments",
    "视频号评论回复": "wechat-channels/v2/video-comments",
    "微信视频号": "wechat-channels/", "视频号": "wechat-channels/",
    "微信公众号": "wechat-mp/", "公众号": "wechat-mp/",
    "微信搜索": "wechat-search/", "微信搜一搜": "wechat-search/",
    "微信视频号详情": "wechat-channels/v2/video-detail", "视频号详情": "wechat-channels/v2/video-detail",
    "图片溯源": "image-source-search", "图片来源": "image-source-search", "查找图片来源": "image-source-search",
    "find image source": "image-source-search", "image source search": "image-source-search",
    "以图搜商品": "product-image-search", "拍照找同款": "product-image-search", "以图找同款": "product-image-search",
    "search products by image": "product-image-search", "product image search": "product-image-search",
    "以图找图": "reverse-image-search", "反向图像搜索": "reverse-image-search",
    "找相似图片": "reverse-image-search", "find similar images": "reverse-image-search",
    "search with image": "reverse-image-search", "视觉搜索": "reverse-image-search",
    "以图搜图": "reverse-image-search",
    "反向搜图": "reverse-image-search",
    "反向图片搜索": "reverse-image-search",
    "识图搜索": "reverse-image-search",
    "reverse image search": "reverse-image-search",
    "visual search": "reverse-image-search", "search by image": "reverse-image-search",

    "聊天": "chat", "对话": "chat", "聊天模型": "chat", "对话模型": "chat",
    "网页搜索": "web-search", "网络搜索": "web-search",
    "搜网页": "web-search", "搜索网页": "web-search", "联网搜索": "web-search",
    "画图": "text-to-image", "绘图": "text-to-image", "生图": "text-to-image",
    "ai绘画": "text-to-image", "ai画图": "text-to-image", "ai生图": "text-to-image",
    "ai绘图": "text-to-image", "绘画": "text-to-image", "作图": "text-to-image",
    "文生图": "text-to-image", "图生图": "image-to-image",
    "文生视频": "text-to-video", "图生视频": "image-to-video",
    "文字转语音": "text-to-speech", "语音合成": "text-to-speech",
    "语音转文字": "speech-to-text", "语音识别": "speech-to-text",
    "音乐生成": "text-to-music", "图片编辑": "image-editing",
    "图像生成": "text-to-image", "文本生成图片": "text-to-image", "文字生成图片": "text-to-image",
    "文字生成视频": "text-to-video", "文本生成视频": "text-to-video",
    "图片生成视频": "image-to-video", "照片生成视频": "image-to-video",
    "图片反推提示词": "image-to-prompt", "视频反推提示词": "video-to-prompt",
    "背景移除": "remove-background", "去除背景": "remove-background", "抠图": "remove-background",
    "去背景": "remove-background", "一键抠图": "remove-background", "图片抠图": "remove-background",
    "照片去背景": "remove-background", "去掉背景": "remove-background", "移除背景": "remove-background",
    "background remover": "remove-background", "remove bg": "remove-background", "remove-bg": "remove-background",
    "图片生成": "text-to-image",
    "生成图片": "text-to-image",
    "视频生成": "text-to-video",
    "生成视频": "text-to-video",
    "图片转视频": "image-to-video",
    "照片转视频": "image-to-video",
    "文本转语音": "text-to-speech",
    "语音转文本": "speech-to-text",
    "音频转文字": "speech-to-text",
    "super resolution": "upscaling", "super-resolution": "upscaling",
    "超分辨率": "upscaling", "超分": "upscaling",
    "图片去背景": "remove-background",
    "识别图片": "vision",
    "图片识别": "vision",
    "3d建模": "3d-modeling",
    "三维建模": "3d-modeling",
    "生成3d模型": "3d-modeling",
    "3d modeling": "3d-modeling",
    "3d modelling": "3d-modeling",
    "3d model generation": "3d-modeling",
    "混元3d": "tencent/hunyuan-3d/",
    "腾讯混元3d": "tencent/hunyuan-3d/",
    "hunyuan3d": "tencent/hunyuan-3d/",
    "多图转3d": "multiview-to-3d",
    "多视图转3d": "multiview-to-3d",
    "多图生3d": "multiview-to-3d",
    "图生3d": "image-to-3d",
    "图片转3d": "image-to-3d",
    "文生3d": "text-to-3d",
    "视频剪辑": "video-edit",
    "视频延长": "video-extend",
    "生成音乐": "text-to-music",
    "background removal": "remove-background",
    "remove background": "remove-background",
    "image generation": "text-to-image",
    "generate images": "text-to-image",
    "video generation": "text-to-video",
    "generate videos": "text-to-video",
    "speech synthesis": "text-to-speech",
    "虚拟试衣": "virtual-try-on", "虚拟换装": "virtual-try-on", "图片换装": "virtual-try-on",
    "virtual try on": "virtual-try-on", "virtual try-on": "virtual-try-on",
    "图片分割": "image-segmentation", "图像分割": "image-segmentation", "image segmentation": "image-segmentation",
    "图片扩图": "image-outpaint", "扩图": "image-outpaint", "图像扩展": "image-outpaint",
    "image outpainting": "image-outpaint", "zoom out": "image-outpaint",
    "视角调整": "viewpoint-change", "多角度图片": "viewpoint-change", "change viewpoint": "viewpoint-change",
    "图像编辑": "image-editing", "照片编辑": "image-editing",
    "会议转写": "speech-to-text", "会议录音转文字": "speech-to-text", "meeting transcription": "speech-to-text",
    "音频降噪": "audio-denoising", "录音降噪": "audio-denoising", "去除背景噪音": "audio-denoising",
    "audio denoising": "audio-denoising", "noise reduction": "audio-denoising",
    "声音克隆": "voice-cloning", "语音克隆": "voice-cloning", "voice cloning": "voice-cloning",
    "人声分离": "stem-separation", "音轨分离": "stem-separation", "stem separation": "stem-separation",
    "视频配音": "dubbing", "video dubbing": "dubbing",
    "录音转文字": "speech-to-text", "录音转文本": "speech-to-text", "录音转写": "speech-to-text",
    "transcribe recording": "speech-to-text", "recording transcription": "speech-to-text",
    "audio transcription": "speech-to-text", "audio to text": "speech-to-text",
    "audio-to-text": "speech-to-text", "speech recognition": "speech-to-text",
    "语音转写": "speech-to-text", "语音转录": "speech-to-text", "音频转文本": "speech-to-text",
    "video editing": "video-edit",
    "music generation": "text-to-music",
}

TAGGED_TASKS = {"image-segmentation", "image-outpaint", "virtual-try-on", "viewpoint-change",
                "voice-cloning", "audio-denoising", "stem-separation", "dubbing"}

OUTPUT_TYPES = {"virtual-try-on": "image", "image-segmentation": "image",
                "image-outpaint": "image", "viewpoint-change": "image",
                "text-to-image": "image", "image-to-image": "image", "text-to-video": "video",
                "image-to-video": "video", "remove-background": "image"}

TASK_TYPES = {
    **dict.fromkeys(DATA_QUERIES, "api"),
    **MEDIA_CATEGORIES,
    **dict.fromkeys(EMBEDDING_TASKS, "embedding"),
    **dict.fromkeys(LLM_CAPABILITIES, "llm"),
    **UPSCALE_TYPES,
    "会议转写": "audio", "会议录音转文字": "audio", "meeting transcription": "audio",
    "录音转文字": "audio", "录音转文本": "audio", "录音转写": "audio",
    "transcribe recording": "audio", "recording transcription": "audio",
    "图片去背景": "image", "识别图片": "llm", "图片识别": "llm",
    "background removal": "image", "remove background": "image",
}


def is_upcoming(row):
    return row.get("status") == "coming_soon" or "coming-soon" in (row.get("tags") or [])


def catalog_heading(row, distinguish=False):
    title = " ".join((row.get("display_name") or "").casefold().split())
    if not title.endswith(" api"):
        title += " api"
    if distinguish:
        title += " (" + row["name"].casefold() + ")"
    return title + (": availability" if is_upcoming(row) else ": pricing, parameters and code examples")


def task_phrases(tokens):
    """Join only known tasks. Keep vendor terms and literal IDs separate."""
    result = []
    start = 0
    while start < len(tokens):
        for size in (4, 3, 2):
            if start + size > len(tokens):
                continue
            parts = tokens[start:start + size]
            spaced = " ".join(parts)
            compact = "".join(parts)
            if spaced in TASK_ALIASES:
                result.append(spaced)
            elif compact in TASK_ALIASES:
                result.append(compact)
            elif size == 3 and parts[1] == "to" and "-".join(parts) in TASK_ALIASES.values():
                result.append("-".join(parts))
            else:
                continue
            start += size
            break
        else:
            result.append(tokens[start])
            start += 1
    return result


def load(path: str, remote: bool):
    if remote:
        if sys.stderr.isatty():
            print(f"Fetching {path} from GitHub...", file=sys.stderr, flush=True)
        headers = {"User-Agent": "sandbase-example/0.1", "Accept-Encoding": "gzip"}
        req = urllib.request.Request(RAW_BASE + path, headers=headers)
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = bytearray()
            length = resp.headers.get("Content-Length", "")
            total = int(length) if length.isdecimal() else None
            interactive = sys.stderr.isatty()
            suffix = f" / {total:,} bytes" if total is not None else ""
            last_update = None
            displayed = 0
            # read1 returns available bytes without waiting to fill a 64 KiB block.
            while chunk := resp.read1(64 * 1024):
                data.extend(chunk)
                if interactive:
                    now = time.monotonic()
                    if last_update is None or now - last_update >= 0.25:
                        print(f"\rReceived {len(data):,} bytes{suffix}", end="", file=sys.stderr, flush=True)
                        last_update = now
                        displayed = len(data)
            if interactive:
                if displayed != len(data):
                    print(f"\rReceived {len(data):,} bytes{suffix}", end="", file=sys.stderr)
                print(file=sys.stderr)
            if total is not None and len(data) != total:
                raise ValueError(f"Incomplete download of {path} ({len(data):,} of {total:,} bytes)")
            if resp.headers.get("Content-Encoding", "").lower() == "gzip":
                return json.loads(gzip.decompress(data))
            return json.loads(data)
    with (REPO / path).open("rb") as source:
        if path == "catalog/index.json" and source.peek(4).startswith(b"PK\x03\x04"):
            raise ValueError("Extract the ZIP before opening the catalog")
        return json.load(source)


READ_ERRORS = (OSError, EOFError, zlib.error, http.client.HTTPException, ValueError)


def remote_free_index():
    """Use the generated subset only when it can answer the same search."""
    try:
        data = load("catalog/free.json", True)
        rows = data["models"]
        if (data["scope"] == "free" and isinstance(data["generated_at"], str)
                and isinstance(rows, list) and data["count"] == len(rows)
                and all(row["name"].endswith(":free")
                        and all(isinstance(row[k], str) for k in ("type", "vendor", "description"))
                        and isinstance(row["tags"], list) and all(isinstance(t, str) for t in row["tags"])
                        and isinstance(row.get("display_name") or "", str) and "price" in row
                        for row in rows)):
            return data
    except READ_ERRORS + (KeyError, TypeError, AttributeError):
        pass
    print("Free index unavailable. Trying the full catalog.", file=sys.stderr)
    return None


def validate_index(data):
    if not isinstance(data, dict):
        raise ValueError("Expected a catalog object")
    if data.get("scope") == "free":
        raise ValueError("This is the free subset, not the full index")
    if "name" in data and "models" not in data:
        raise ValueError("This is a single model record")
    rows = data.get("models")
    if (not isinstance(rows, list) or not rows or data.get("count") != len(rows)
            or not isinstance(data.get("generated_at"), str)):
        raise ValueError("Missing or incomplete model list")
    ids = set()
    for row in rows:
        if (not isinstance(row, dict)
                or not all(isinstance(row.get(k), str) for k in ("name", "type", "vendor", "description"))
                or not isinstance(row.get("display_name") or "", str)
                or not isinstance(row.get("tags"), list) or not all(isinstance(tag, str) for tag in row["tags"])
                or not isinstance(row.get("price"), dict)):
            raise ValueError("Invalid model entry")
        if not row["name"].strip() or row["name"] in ids:
            raise ValueError("Duplicate or blank model ID")
        ids.add(row["name"])


# Match only the published uncached text formula shapes. Never evaluate a
# catalog expression. Cache reads/writes and image output are zero here.
_RATE = r"[0-9]+(?:\.[0-9]{1,6})?"
_TEXT = rf"usage\.prompt_tokens \* ({_RATE}) / 1000000 \+ usage\.completion_tokens \* ({_RATE}) / 1000000"
_CACHE = (rf"(?: - usage\.cached_tokens \* {_RATE} / 1000000)?"
          rf"(?: \+ usage\.cache_creation_tokens \* {_RATE} / 1000000)?"
          rf"(?: \+ \(usage\.cache_creation_1h_tokens \?\? 0\) \* {_RATE} / 1000000)?")
_TIER = re.compile(rf"usage\.prompt_tokens (>=?) ([0-9]+) \? \({_TEXT}{_CACHE}\) : ")
_IMAGE_TEXT = re.compile(
    rf"usage\.prompt_tokens \* ({_RATE}) / 1000000 \+ "
    rf"\(usage\.completion_tokens - \(usage\.output_image_tokens \?\? 0\)\) \* ({_RATE}) / 1000000"
    rf" \+ \(usage\.output_image_tokens \?\? 0\) \* {_RATE} / 1000000")


def _tier_number(value):
    return float(value) if "." in value else int(value)


def text_rates(price):
    """Return ascending [inclusive prompt threshold, input USD/M, output USD/M]."""
    if price.get("currency") != "USD" or price.get("model") != "per_token":
        return []
    tokens = price.get("per_million_tokens", {})
    base = [tokens.get("input"), tokens.get("output")]
    if not all(type(x) in (int, float) and 0 <= x <= 1000000 and round(x, 6) == x for x in base):
        return []
    formula = price.get("formula")
    tiers = []
    if formula and not isinstance(formula, str):
        return []
    if formula:
        while match := _TIER.match(formula):
            op, threshold, incoming, outgoing = match.groups()
            lower = int(threshold) + (op == ">")
            if lower <= 0 or (tiers and lower >= tiers[-1][0]):
                return []
            tiers.append([lower, _tier_number(incoming), _tier_number(outgoing)])
            formula = formula[match.end():]
        last = re.fullmatch(rf"\({_TEXT}\)", formula) if tiers else _IMAGE_TEXT.fullmatch(formula)
        if not last or [_tier_number(x) for x in last.groups()] != base:
            return []
    return [[0, *base], *reversed(tiers)]


def check_base_price(summary, pricing):
    # Compare published amounts only. Never interpret provider formulas.
    if not isinstance(pricing, dict) or pricing.get("currency") != "USD":
        raise ValueError("Invalid USD pricing")
    if summary.get("model") != pricing.get("model") or bool(summary.get("free_quota")) != bool(pricing.get("free_quota")):
        raise ValueError("Billing model or free quota mismatch")
    tokens = pricing.get("per_million_tokens", {})
    examples = pricing.get("price_examples", [])
    if not isinstance(tokens, dict) or not isinstance(examples, list):
        raise ValueError("Invalid price details")
    amounts = [e["usd"] for e in examples if isinstance(e, dict) and e.get("usd") is not None]
    if not all(type(amount) in (float, int) for amount in amounts):
        raise ValueError("Invalid price examples")
    expected = {}
    if "per_call" in pricing:
        expected["usd_per_call"] = pricing["per_call"]
    if "per_million_tokens" in pricing:
        expected["usd_per_million_tokens"] = {k: tokens[k] for k in ("input", "output") if k in tokens}
    if amounts:
        expected.update(usd_from=min(amounts), usd_to=max(amounts))
    elif "reference_price" in pricing:
        expected["usd_reference"] = pricing["reference_price"]
    if expected != {k: v for k, v in summary.items() if k.startswith("usd_")}:
        raise ValueError("Price mismatch")


def check_record(index, model, rec):
    if not isinstance(rec, dict) or rec.get("name") != model["name"]:
        raise ValueError("Model ID mismatch")
    if "type" in rec and model["type"] != rec["type"]:
        raise ValueError("Model type mismatch")
    schema = rec.get("input_schema")
    if schema is None:
        schema = {}
    if not isinstance(schema, dict) or not isinstance(schema.get("properties", {}), dict):
        raise ValueError("Invalid input schema")
    required = schema.get("required", [])
    if not isinstance(required, list) or not all(isinstance(key, str) for key in required):
        raise ValueError("Invalid required inputs")
    # Versioned indexes omit required_inputs only when the list is empty.
    if ("catalog_version" in index or "required_inputs" in model) and required != model.get("required_inputs", []):
        raise ValueError("Required inputs mismatch")
    if "catalog_version" in index and "model" in model["price"]:
        check_base_price(model["price"], rec.get("pricing"))
        if model["type"] == "llm" and not is_upcoming(model):
            tiers = text_rates(rec["pricing"])
            if model["price"].get("text_tiers") != (tiers if len(tiers) > 1 else None):
                raise ValueError("Text pricing tier mismatch")


def read_catalog(path, remote, parser):
    try:
        data = load(path, remote)
        if path == "catalog/index.json":
            validate_index(data)
        return data
    except READ_ERRORS as exc:
        if remote and sys.stderr.isatty():
            print(file=sys.stderr)
        tip = "Retry or use a local checkout." if remote else "Run from a complete checkout or pass --remote."
        parser.error(f"Cannot read {path}: {exc}. {tip}")


CATALOG_TYPES = ("api", "llm", "embedding", "image", "audio", "video", "multimodal")
PRICE_UNITS = ("call", "input", "output")


def comparable_price(row):
    price = row.get("price") or {}
    rates = price.get("usd_per_million_tokens") or {}
    if row.get("type") == "embedding" and rates.get("output") == 0 and type(rates.get("input")) in (int, float):
        return {**price, "usd_per_million_tokens": {k: v for k, v in rates.items() if k != "output"}}
    # Older media snapshots can have zero placeholder rates and paid examples.
    if (row.get("type") not in ("llm", "embedding")
            and price.get("usd_per_million_tokens") == {"input": 0, "output": 0}
            and isinstance(price.get("usd_from"), (int, float)) and price["usd_from"] > 0):
        return {k: v for k, v in price.items() if k != "usd_per_million_tokens"}
    return price


def valid_rate(value):
    return type(value) in (int, float) and value >= 0 and math.isfinite(value)


def token_price_detail(price):
    rates = price["usd_per_million_tokens"]
    if not isinstance(rates, dict) or not all(map(valid_rate, rates.values())):
        return None
    if rates.keys() == {"input"} and "text_tiers" not in price:
        return f"${rates['input']} per 1M input tokens"
    if rates.keys() != {"input", "output"}:
        return None
    base = f"${rates['input']} input / ${rates['output']} output per 1M tokens"
    if "text_tiers" not in price:
        return base
    tiers = price["text_tiers"]
    if not isinstance(tiers, list) or not tiers:
        return None
    lines = [base]
    previous = -1
    for tier in tiers:
        if not isinstance(tier, list) or len(tier) != 3 or not all(map(valid_rate, tier)):
            return None
        start, incoming, outgoing = tier
        if type(start) is not int or start <= previous:
            return None
        if previous == -1:
            if tier != [0, rates["input"], rates["output"]]:
                return None
        else:
            lines.append(f"    From {start:,} input tokens: ${incoming} input / ${outgoing} output per 1M tokens")
        previous = start
    return "\n".join(lines)


def search_detail(row):
    if is_upcoming(row):
        return "Coming soon (not callable)"
    price = comparable_price(row)
    detail = json.dumps(price)
    # Only abbreviate known shapes. Keep extra pricing rules visible.
    keys = price.keys() - {"model"}
    model = price.get("model")
    if (model in ("per_call", "free") and keys in ({"usd_per_call"}, {"usd_per_call", "free_quota"})
            and valid_rate(price["usd_per_call"]) and type(price.get("free_quota", False)) is bool):
        detail = f"${price['usd_per_call']} per call"
        if price.get("free_quota"):
            detail += " | Shared free quota, overage may be billed"
    elif model == "per_token" and keys in ({"usd_per_million_tokens"}, {"usd_per_million_tokens", "text_tiers"}):
        detail = token_price_detail(price) or detail
    elif keys == {"usd_from", "usd_to"}:
        low, high = price["usd_from"], price["usd_to"]
        if valid_rate(low) and valid_rate(high) and low <= high:
            detail = f"Example ${low}" if low == high else f"Examples ${low}–${high} (not a cap)"
    elif keys == {"usd_reference"}:
        value = price["usd_reference"]
        if valid_rate(value):
            method = "Formula" if model == "formula" else "Usage-based" if model == "usage_based" else ""
            detail = (method + " | " if method else "") + f"Estimate ${value}"
    required = row.get("required_inputs")
    if (row.get("type") in ("api", "image", "audio", "video") and isinstance(required, list)
            and required and all(isinstance(key, str) and key for key in required)):
        detail += " | Required: " + ", ".join(json.dumps(key, ensure_ascii=False)[1:-1] for key in required)
    return detail


def unit_price(row, unit):
    if is_upcoming(row):
        return None
    price = comparable_price(row)
    tokens = price.get("usd_per_million_tokens") or {}
    value = price.get("usd_per_call") if unit == "call" else tokens.get(unit)
    if valid_rate(value):
        return value
    return None


CLI_LAUNCHER = r"(?:sandbase(?:\.cmd)?|npx(?:\.cmd)? (?:--registry=https://registry\.npmjs\.org )?-y @sandbaseai/cli@latest)"


def join_command_lines(text):
    if re.match(r"(?:sandbase|npx|python3|py)\b", text):
        return re.sub(r"[ \t][\\`^]\r?\n[ \t]*", " ", text)
    return text


def offline_inspection(value):
    match = re.fullmatch(r"(?:python3|py -3) examples/python/import_catalog\.py --show (\S+)"
                         r"(?: --field ([A-Za-z0-9_][A-Za-z0-9_-]*))?(?: --json)?", value)
    if match and (valid_model_id(match[1]) or TOOL_NAME.fullmatch(match[1])):
        return match


def search_text(value):
    # Fold keyboard variants only for local search, never for links or executable input.
    if "://" in value or re.match(r'(?:platform:"|sandbase |npx |python3 |py -3 )', value, re.I):
        return value
    text = re.sub(r"[Ａ-Ｚａ-ｚ０-９／：．＿－]", lambda m: chr(ord(m[0]) - 0xFEE0), value)
    text = re.sub(r"[Bb]\s+站", "b站", text.replace("\u200b", "")).strip()
    # Strip prose only around a single valid reference. A dot may be part of the ID.
    candidate = re.sub(r"^(?:模型 *ID|model +ID|API +ID) *: *", "", text, flags=re.I)
    candidate = candidate.rstrip("。，、,；;！!？?").strip()
    if candidate.startswith("**") and candidate.endswith("**"):
        candidate = candidate[2:-2].strip()
    if len(candidate) > 2 and candidate[0] + candidate[-1] in ('``', '""', "''", "“”", "‘’", "「」"):
        candidate = candidate[1:-1].strip()
    return candidate if valid_model_id(candidate) or TOOL_NAME.fullmatch(candidate) else text


def inspection_query(text, parser=None):
    """Extract only a catalog ID. Never execute a command or follow a pasted URL."""
    value = join_command_lines(text.strip())
    record_path = value.replace("\\", "/").removeprefix("./")
    if re.fullmatch(r"(?:docs/models/[^\s?#\\]+\.md|catalog/models/[^\s?#\\]+\.json)", record_path):
        value = "https://github.com/sandbaseai/sandbase/blob/main/" + record_path
    link = re.fullmatch(r"\[(`?)([A-Za-z0-9._:/-]{1,160})\1\]\((?:\.\./|docs/)?models/([^()\s]+)\.md\)", value)
    if link:
        label, path = link.group(2, 3)
        if valid_model_id(label) and path == label.replace(":", "~3A"):
            return label
        return value
    # IDs copied from Markdown, JSON snippets or localized prose.
    if len(value) > 2 and value[0] + value[-1] in ('``', '""', "''", "“”", "‘’", "「」"):
        inner = value[1:-1]
        if valid_model_id(inner) or TOOL_NAME.fullmatch(inner):
            return inner
    check = re.match(r"(?:python3|py -3) -I examples/python/check_example\.py(?: |$)", value)
    if check:
        match = re.fullmatch(r"(\S+)(?: --language (?:python|js|go))?", value[check.end():])
        if match and (valid_model_id(match[1]) or TOOL_NAME.fullmatch(match[1])):
            return match[1]
        if parser:
            parser.error("Paste only the catalog ID, MCP tool name or a complete offline example check command.")
        return text
    if re.match(r"(?:python3|py -3) examples/python/import_catalog\.py(?: |$)", value):
        match = offline_inspection(value)
        if match:
            return match[1]
        if parser:
            parser.error("Paste only the model ID or MCP tool name after --show, e.g. exa/search.")
        return text
    setup = re.match(CLI_LAUNCHER + r"[ \t]+llm(?:[ \t]+|$)", value)
    if setup:
        args = value[setup.end():]
        match = (re.fullmatch(r"--model[ \t]+(\S+)", args) or
                 re.fullmatch(r"[a-z0-9-]+[ \t]+--model[ \t]+(\S+)[ \t]+--dry-run", args))
        if match and valid_model_id(match[1]):
            return match[1]
        if parser:
            parser.error("Paste the model ID or a complete catalog setup command with one --model.")
        return text
    inspect = re.fullmatch(CLI_LAUNCHER + r"[ \t]+inspect([ \t][^\r\n]+)", value)
    # Ignore one client selector without looking up credentials or running the CLI.
    args = re.sub(r"[ \t]--client(?:=|[ \t]+)[a-z0-9][a-z0-9-]{0,47}(?=[ \t]|$)",
                  "", inspect[1], count=1).rstrip() if inspect else ""
    command = re.fullmatch(
        r"[ \t]+"
        r"""(?:(?:--json|-j)[ \t]+)?(?:--name(?:[ \t]+|=)|-n[ \t]*)?(["']?)([^\s"']+)\1"""
        r"(?:[ \t]+(?:--json|-j))?", args)
    if command:
        model = command[2]
        if TOOL_NAME.fullmatch(model):
            return model
    elif value.startswith("https://www.sandbase.ai/"):
        store = re.fullmatch(r"https://www\.sandbase\.ai/(model|models|apis)/([^\s?#\\]+?)/?(?:#[^\s]*)?", value)
        if not store:
            return text
        model = urllib.parse.unquote(store[2])
        if store[1] == "models" and re.fullmatch(r"deepseek/deepseek-v4\.1-flash(?:-1214)?-free", model):
            model = model[:-5] + ":free"
    elif value.startswith(("https://github.com/", "https://raw.githubusercontent.com/")):
        doc = re.fullmatch(
            r"https://(?:github\.com/sandbaseai/sandbase/blob/|raw\.githubusercontent\.com/sandbaseai/sandbase/(?:refs/heads/)?)"
            r"(?:main|[0-9a-fA-F]{40})/(?:docs/models/([^\s?#\\]+)\.md|catalog/models/([^\s?#\\]+)\.json)(?:\?plain=1)?(?:#[^\s]*)?", value)
        if not doc:
            return text
        # Undo safe_model_component's Windows escaping without fetching the URL.
        model = re.sub(r"~([\dA-F]{2})", lambda m: chr(int(m[1], 16)), urllib.parse.unquote(doc[1] or doc[2]))
    elif value.startswith("https://sandbaseai.github.io/cli/"):
        url = urllib.parse.urlsplit(value)
        allowed = {"model", "client", "shell", "python", "lang"}
        estimate = url.path in ("/cli/text-cost/", "/cli/zh/text-cost/")
        inspection = url.path in ("/cli/", "/cli/zh/") and url.fragment == "inspect"
        free_guide = url.path in ("/cli/free-models/", "/cli/zh/free-models/")
        if free_guide:
            if url.fragment not in ("", "http-401", "http-402", "http-429", "http-503", "trace-reader", "reply"):
                return text
        elif estimate or inspection:
            allowed.update(("input", "output"))
        elif url.path in ("/cli/sdk-offline/", "/cli/zh/sdk-offline/"):
            if url.fragment not in ("", "examples"):
                return text
        elif url.path in ("/cli/api-quota/", "/cli/zh/api-quota/"):
            if url.fragment not in ("", "inspect", "main", "eligibility", "remaining", "exhausted", "http-503", "trace-reader", "examples", "chat"):
                return text
        elif url.path not in ("/cli/", "/cli/zh/") or url.fragment not in ("", "inspect", "preview"):
            return text
        try:
            if estimate:
                # Only extract an ID. Comparison links can carry a selected model too.
                fragment = urllib.parse.parse_qs(url.fragment, keep_blank_values=True, max_num_fields=2, errors="strict")
                if fragment.keys() - {"filter", "catalog"} or any(len(v) != 1 for v in fragment.values()):
                    return text
            fields = urllib.parse.parse_qs(url.query, keep_blank_values=True, max_num_fields=len(allowed),
                                           strict_parsing=True, errors="strict")
        except ValueError:
            return text
        if ("model" not in fields
                or any(len(values) != 1 for values in fields.values())
                or fields.keys() - allowed
                or ("shell" in fields and fields["shell"] != ["cmd"])
                or ("python" in fields and fields["python"] != ["py"])
                or ("lang" in fields and fields["lang"][0] not in ("python", "js", "go"))
                or ("client" in fields and not re.fullmatch(r"[\w-]+", fields["client"][0]))):
            return text
        if inspection and {"input", "output"}.intersection(fields):
            for key in ("input", "output"):
                count = fields.get(key, [""])[0]
                if not re.fullmatch(r"[0-9]{1,9}", count) or not (1 if key == "input" else 0) <= int(count) <= 100000000:
                    return text
        model = fields["model"][0]
        if free_guide and not model.endswith(":free"):
            return text
        if url.fragment == "preview" and model != "exa/search":
            return text
    else:
        return text
    return model if valid_model_id(model) else text


def valid_model_id(model):
    return (len(model) <= 160 and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]*(?:/[A-Za-z0-9._:-]+)+", model)
            and not set(model.split("/")).intersection({".", ".."}))


def shared_filters(link, parser, *, single=False):
    """Read the fragment produced by the public catalog without fetching the URL."""
    error = "Invalid or incomplete catalog link. Copy the full SandBase filter link or use --search with keywords."
    try:
        url = urllib.parse.urlsplit(link.strip())
        if (url.scheme != "https" or url.netloc != "sandbaseai.github.io"
                or url.path not in ("/cli/catalog/", "/cli/zh/catalog/")
                or not url.fragment.startswith("filters=")):
            parser.error(error)
        raw = url.fragment[8:]
        if re.search(r"%(?![0-9A-Fa-f]{2})", raw):
            parser.error(error)
        fields = urllib.parse.parse_qs(raw, keep_blank_values=True, max_num_fields=5,
                                       strict_parsing=True, errors="strict")
    except ValueError:
        parser.error(error)
    if any(key not in {"q", "type", "free", "sort", "limit"} or len(values) != 1 for key, values in fields.items()):
        parser.error(error)
    query = fields.get("q", [""])[0]
    if single and (fields.keys() != {"q"} or not (valid_model_id(query) or TOOL_NAME.fullmatch(query))):
        parser.error("Use --search for a catalog filter link. --show needs one model ID or MCP tool name.")
    kind = fields.get("type", [""])[0]
    sort = fields.get("sort", [None])[0]
    free = fields.get("free", [None])[0]
    limit = fields.get("limit", [None])[0]
    if (len(query.encode("utf-16-le")) > 512 or not (query.strip() or kind or free or sort)
            or (limit is not None and not re.fullmatch(r"[1-9][0-9]?|100", limit))
            or (sort is not None and sort not in PRICE_UNITS)
            or (kind and kind not in CATALOG_TYPES)
            or free not in (None, "1")):
        parser.error(error)
    return query.strip() or None, kind or None, free == "1", sort, int(limit) if limit else None


MEDIA_OPTIONS = {"duration", "resolution", "aspect_ratio", "quality", "texture_resolution", "generate_audio", "generate_audio_switch", "output_format", "image_number", "num_images", "dynamic_range"}


TRAVEL_ROUTES = {
    "google-flights/search": "Airport or location codes, e.g. CDG to AUS",
    "naver/flights": "IATA airport or city codes, e.g. ICN to NRT",
    "skyscanner/flights": "Skyscanner place IDs, e.g. 95673577 to 95565041",
    "omio/search": "Omio place IDs, e.g. 376217 to 376946",
}


MEDIA_FIELDS = {
    "model_url": "3D model", "imgUrl": "Image", "base64_image": "Image", "voice_url": "Voice",
    "upload_audio_id": "Audio", "mask": "Mask", "img_pos": "Image position",
    "mask_start_seconds": "Start time", "mask_end_seconds": "End time",
}


VIDEO_INPUTS = {
    "youtube/video-transcript": {"id", "url"},
    "youtube/video-transcript-full": {"url"},
    "youtube/video-captions": {"videoId"},
    "youtube/web-v2/video-captions": {"video_id", "video_url"},
    "bilibili/transcript": {"url", "cid"},
    "bilibili/video-caption": {"bvid", "aid", "cid"},
    "bilibili/web/video-subtitle": {"a_id", "c_id"},
    "douyin/transcript": {"url"},
    "tiktok/video-transcript": {"url"},
    "tiktok/video-transcript-full": {"url"},
}


def media_hint(key, field, name=""):
    if key in MEDIA_OPTIONS:
        parts = []
        value = field.get("default")
        if isinstance(value, (str, bool)) or (type(value) in (int, float) and math.isfinite(value)):
            parts.append("Default " + json.dumps(value, ensure_ascii=False))
        description = field.get("description")
        if isinstance(description, str) and description.strip():
            parts.append(" ".join(description.split()))
        return " · ".join(parts)
    match = re.fullmatch(r"^(?:(?:first|end|reference|input|human|garment|texture|style|ref|front|back|left|right|top|bottom|left_front|right_front)_)?(audio|image|video)(?:s|_urls?|_references)?$", key)
    label = match.group(1).title() if match else MEDIA_FIELDS.get(key)
    if key in VIDEO_INPUTS.get(name, ()):
        label = "Video"
    if key == "url" and name in {"google/lens", "yandex/reverse-image"}:
        label = "Image"
    if key == "input_url" and name == "sandbase/audio-to-midi":
        label = "Audio"
    if label and isinstance(field.get("description"), str):
        description = " ".join(field["description"].split())
        if description and description.isprintable():
            return f"{label} input: {description}"
    return ""


def input_type(field, depth=0):
    if not isinstance(field, dict) or depth > 3:
        return "?"
    alternatives = field.get("anyOf") or field.get("oneOf")
    if not field.get("type") and isinstance(alternatives, list):
        return " | ".join(input_type(value, depth + 1) for value in alternatives)
    kind = field.get("type")
    if isinstance(kind, list):
        return " | ".join(kind)
    if kind == "array" and field.get("items") is not None:
        return "array<" + input_type(field["items"], depth + 1) + ">"
    return kind or ("enum" if isinstance(field.get("enum"), list) and field["enum"] else "?")


def input_limits(field, enum_limit=6):
    for low, high, label in (("minimum", "maximum", "Value"),
                             ("minLength", "maxLength", "Characters"),
                             ("minItems", "maxItems", "Items")):
        a, b = field.get(low), field.get(high)
        if low == "minimum":
            left, right = field.get("exclusiveMinimum"), field.get("exclusiveMaximum")
            if type(left) in (int, float) and (a is None or left >= a):
                yield f"Value > {left}"
                a = None
            if type(right) in (int, float) and (b is None or right <= b):
                yield f"Value < {right}"
                b = None
            if field.get("multipleOf"):
                yield f"Multiple of {field['multipleOf']}"
        if a is not None and b is not None:
            yield f"{label} = {a}" if a == b else f"{label} {a}–{b}"
        elif a is not None:
            yield f"{label} ≥ {a}"
        elif b is not None:
            yield f"{label} ≤ {b}"
    if field.get("type") == "array" and isinstance(field.get("items"), dict):
        for limit in input_limits(field["items"]):
            yield "Each item: " + limit
    if field.get("format"):
        yield "Format " + field["format"]
    if field.get("pattern"):
        yield "Pattern " + field["pattern"]
    values = field.get("enum")
    if isinstance(values, list) and values:
        options = ", ".join(json.dumps(v, ensure_ascii=False) for v in values[:enum_limit])
        if len(values) > enum_limit:
            options += f" … ({len(values)} total, use --json for all)"
        yield "Allowed values " + options


def single_edit(left, right):
    """One inserted, removed, replaced or transposed character."""
    if abs(len(left) - len(right)) > 1:
        return False
    if len(left) > len(right):
        left, right = right, left
    i = next((i for i, c in enumerate(left) if c != right[i]), len(left))
    if len(left) < len(right):
        return left[i:] == right[i + 1:]
    return left[i + 1:] == right[i + 1:] or (
        left[i:i + 2] == right[i:i + 2][::-1] and left[i + 2:] == right[i + 2:])


def suggest_ids(query, names, cutoff):
    """Match case-insensitively, but always suggest IDs exactly as published."""
    by_key = {}
    for name in names:
        by_key.setdefault(name.casefold(), []).append(name)
    key = query.casefold()
    if key in by_key:
        return by_key[key][:3]
    close = difflib.get_close_matches(key, by_key, n=3, cutoff=cutoff)
    return [name for match in close for name in by_key[match]][:3]


def suggest_catalog_ids(query, candidates, models):
    """Correct the ID within its vendor, or a unique vendor typo with an exact suffix."""
    if len(query) > 160:
        return []
    vendor, _, suffix = query.casefold().partition("/")
    if not vendor or not suffix:
        return []
    prefix = vendor + "/"
    if any(row["name"].casefold().startswith(prefix) for row in models):
        names = [row["name"] for row in candidates if row["name"].casefold().startswith(prefix)]
        return suggest_ids(query, names, cutoff=0.8)
    alternatives = []
    for row in candidates:
        provider, _, path = row["name"].casefold().partition("/")
        if path == suffix and single_edit(vendor, provider):
            alternatives.append(row["name"])
            if len(alternatives) > 1:
                return []
    return alternatives


def suggest_tool_ids(query, rows, free_only):
    """Compare tool suffixes within a provider, retaining original catalog IDs."""
    if len(query) > 160 or not TOOL_NAME.fullmatch(query):
        return []
    scores = []
    for row in rows:
        name = row["name"]
        if (free_only or query.endswith("_free")) and not name.endswith(":free"):
            continue
        prefix = tool_name(name.partition("/")[0]) + "_"
        if not query.startswith(prefix):
            continue
        suffix = tool_name(name)[len(prefix):]
        score = difflib.SequenceMatcher(None, query[len(prefix):], suffix).ratio()
        if score >= 0.8:
            scores.append((score, name))
    return [name for _, name in sorted(scores, reverse=True)[:3]]


class SingleValue(argparse.Action):
    """Reject repeated selectors instead of silently using the last value."""

    def __call__(self, parser, namespace, values, option_string=None):
        if getattr(namespace, self.dest) is not None:
            parser.error(f"Pass {option_string} only once. Remove the duplicate option.")
        setattr(namespace, self.dest, values)


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(
        allow_abbrev=False, exit_on_error=False,
        description="Search the local catalog or inspect a single model without signing in.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""Examples
  python3 examples/python/import_catalog.py --search "free API" --limit 5
  python3 examples/python/import_catalog.py --search 网页搜索 --json
  python3 examples/python/import_catalog.py --show exa/search --json""",
    )
    ap.add_argument("--type", action=SingleValue, help="catalog type or multimodal for image, video and audio models")
    ap.add_argument("--price-sort", action=SingleValue, choices=PRICE_UNITS,
                    help="lowest USD per call or per million input/output tokens first, matching units only")
    ap.add_argument("--search", action=SingleValue, help="match keywords, IDs, vendors or tags, or paste a SandBase CLI command, GitHub model page or catalog link")
    ap.add_argument("--list-tasks", action="store_true", help="list grouped search keywords in Chinese and English")
    ap.add_argument("--free-only", action="store_true", help="only IDs ending in :free (check live terms before use)")
    ap.add_argument("--show", action=SingleValue, help="inspect a catalog ID, quoted llm setup command, MCP tool name, GitHub model page, single-ID catalog link, single-model estimate or CLI pricing link")
    ap.add_argument("--field", action=SingleValue, help="with --show, print matching input fields as JSON (partial names allowed)")
    output = ap.add_mutually_exclusive_group()
    output.add_argument("--tool-name", action="store_true", help="print only the unambiguous MCP tool name for --show")
    output.add_argument("--json", action="store_true", help="print matching summaries as JSON (hint and suggested_ids on no matches), or the full record including input_schema with --show")
    ap.add_argument("--limit", action=SingleValue, type=int, help="maximum rows to display (default 20, shared links use their limit or 15)")
    ap.add_argument("--remote", action="store_true", help="read from GitHub instead of this checkout")
    # Keep pasted values out of argparse errors and require explicit network opt-in.
    try:
        a, unknown = ap.parse_known_args()
    except argparse.ArgumentError as exc:
        # Select only static advice. The exception text can contain the rejected value.
        output_hint = "Choose one output flag with --show exa/search. Use --json or --tool-name without a value."
        hints = {
            "--show": "Provide a model ID, for example --show exa/search.",
            "--field": "Provide a field name, for example --show exa/search --field query.",
            "--search": 'Provide keywords, for example --search "web search".',
            "--type": "Provide a catalog type, for example --type api.",
            "--limit": "Use a positive whole number, for example --limit 5.",
            "--price-sort": "Choose --price-sort call, --price-sort input or --price-sort output.",
            "--json": output_hint,
            "--tool-name": output_hint,
            "--free-only": "Use --free-only without a value.",
            "--remote": "Use --remote without a value to read the catalog from GitHub.",
        }
        ap.error(hints.get(exc.argument_name, "Invalid arguments.") + " See --help.")
    if unknown:
        ap.error("Unknown argument. Quote multi-word searches and spell out options. Only --remote reads from GitHub. See --help.")

    # Restore the field selector from a pasted catalog command without executing it.
    if a.show:
        pasted = offline_inspection(join_command_lines(a.show.strip()))
        if pasted and pasted[2]:
            if a.field is not None:
                ap.error("Use --field only once, either in the pasted command or as a separate flag.")
            a.show, a.field = pasted.groups()

    if a.field is not None:
        if a.show is None or a.tool_name:
            ap.error("Use --field with --show and without --tool-name.")
        needle = re.sub(r"[\s_-]+", "", a.field.casefold())
        if not needle:
            ap.error("Provide a field name, for example --show exa/search --field query.")

    if a.type is not None and a.type not in CATALOG_TYPES:
        ap.error("Choose --type from the supported values. Catalog types: " + ", ".join(CATALOG_TYPES) + ".")

    if a.list_tasks:
        if len(sys.argv) != 2:
            ap.error("Use --list-tasks on its own. To search, use --search with a keyword.")
        groups = {}
        for keyword, task in TASK_ALIASES.items():
            groups.setdefault(task, []).append(keyword)
        print('Use any keyword on the right with --search, for example --search "网页搜索".')
        for task, keywords in groups.items():
            print(task + "  →  " + ", ".join(keywords))
        return

    if a.show is not None:
        if a.search is not None:
            ap.error("Use --search to list matches or --show to inspect one ID. Choose one.")
        conflicts = [flag for flag, value in (("--type", a.type), ("--limit", a.limit),
                                              ("--price-sort", a.price_sort)) if value is not None]
        if conflicts:
            ap.error("Remove " + ", ".join(conflicts) + " when using --show, or use --search to filter results.")

    if a.search:
        a.search = join_command_lines(a.search.strip())
    offline = re.match(r"(?:python3|py -3) examples/python/import_catalog\.py[ \t]+(?![ \t]*--show\b)", a.search or "")
    if offline:
        command = a.search[offline.end():]
        token = re.compile(r"--(free-only|json|type|price-sort|limit|search)(?:[ \t]+|$)")
        argument = re.compile(r"""(?:"([^"\r\n]+)"|'([^'\r\n]+)'|([^\s"';&|<>]+))(?:[ \t]+|$)""")
        error = "Paste only local search filters. Use --search, --type, --free-only, --price-sort, --limit or --json."
        options = {}
        pos = 0
        while pos < len(command):
            flag = token.match(command, pos)
            if not flag or flag[1] in options:
                ap.error(error)
            key, pos = flag[1], flag.end()
            if key in ("free-only", "json"):
                options[key] = True
                continue
            match = argument.match(command, pos)
            if not match:
                ap.error(error)
            text = match[match.lastindex].strip()
            if not text or text.startswith("-") or "://" in text:
                ap.error(error)
            options[key], pos = text, match.end()
        if not options.keys() & {"search", "type", "free-only", "price-sort"}:
            ap.error(error)
        for key, allowed in (("type", CATALOG_TYPES), ("price-sort", PRICE_UNITS)):
            if key in options and options[key] not in allowed:
                ap.error(error)
        if "limit" in options and not re.fullmatch(r"[1-9][0-9]?|100", options["limit"]):
            ap.error(error)
        if a.type and options.get("type", a.type) != a.type:
            ap.error("--type conflicts with the pasted search command.")
        if a.price_sort and options.get("price-sort", a.price_sort) != a.price_sort:
            ap.error("--price-sort conflicts with the pasted search command.")
        a.search = options.get("search")
        a.type = options.get("type", a.type)
        a.price_sort = options.get("price-sort", a.price_sort)
        a.free_only = a.free_only or "free-only" in options
        a.json = a.json or "json" in options
        if "limit" in options and a.limit is None:
            a.limit = int(options["limit"])
    prefix = re.match(CLI_LAUNCHER + r"[ \t]+(?:search|discover)(?:[ \t]+|$)", (a.search or "").strip())
    if prefix:
        command = a.search.strip()[prefix.end():]
        arg = re.compile(r"""(?:(?:-t[ \t]*|--type(?:[ \t]+|=))(api|llm|embedding|image|audio|video|multimodal)|--vendor(?:[ \t]+|=)([a-zA-Z0-9][a-zA-Z0-9._-]*)|(?:-l[ \t]*|--limit(?:[ \t]+|=))([1-9][0-9]?|100)|(-j|--json)|--client(?:[ \t]+|=)([a-z0-9][a-z0-9-]{0,47})|(?:(?:-q[ \t]*|--query(?:[ \t]+|=)))?(?:"([^"\r\n]+)"|'([^'\r\n]+)'|([^\s"';&|<>]+)))(?:[ \t]+|$)""")
        error = 'Paste just the keywords or use sandbase search "web search" -t api.'
        options = {}
        pos = 0
        while pos < len(command):
            match = arg.match(command, pos)
            if not match:
                ap.error(error)
            key = ("type", "vendor", "limit", "json", "client", "query", "query", "query")[match.lastindex - 1]
            text = match[match.lastindex].strip()
            if not text or (text.startswith("-") and key != "json") or "://" in text or key in options:
                ap.error(error)
            options[key] = text
            pos = match.end()
        if "json" in options:
            if a.tool_name or a.show is not None:
                ap.error("Use a JSON search separately from --show and --tool-name.")
            a.json = True
        query = options.get("query", "")
        kind, vendor, limit = options.get("type"), options.get("vendor"), options.get("limit")
        if not query and not vendor and not kind:
            ap.error(error)
        if kind and a.type and kind != a.type:
            ap.error("--type conflicts with the pasted search command.")
        a.type = kind or a.type
        if limit and a.limit is None:
            a.limit = int(limit)
        a.search = f"{query} vendor:{vendor}".strip() if vendor else (query or None)
    for value in (a.search, a.show):
        if value and re.match(r"https://sandbaseai\.github\.io/cli/(?:zh/)?text-cost/", value.strip()):
            fragment = urllib.parse.urlsplit(value.strip()).fragment
            if any(urllib.parse.unquote(field.partition("=")[0]) == "compare" for field in fragment.split("&")):
                ap.error('This link compares models. Pass the full quoted link to python3 examples/python/estimate_text.py "LINK".')
    if a.search:
        a.search = inspection_query(a.search, ap)
    sort_from_flag = bool(a.price_sort)
    link_sort_source = None
    if a.search and "://" in a.search:
        a.search, kind, free, sort, limit = shared_filters(a.search, ap)
        if a.limit is None:
            # Match the first page shown by the web catalog for a shared link.
            a.limit = limit if limit is not None else 15
        if sort and a.price_sort and sort != a.price_sort:
            ap.error("--price-sort conflicts with the shared filter.")
        if sort:
            link_sort_source = (f"sort={sort} and its adjacent & from the shared link"
                                if a.search or kind or free else "--search and its sort-only link")
        a.price_sort = sort or a.price_sort
        if a.type and kind and a.type != kind:
            ap.error("--type conflicts with the shared filter. Remove --type or edit the link.")
        a.type = kind or a.type
        a.free_only = a.free_only or free

    if a.show is not None:
        a.show = a.show.strip()
        if re.match(r"https://sandbaseai\.github\.io/cli/(?:zh/)?catalog/", a.show):
            a.show = shared_filters(a.show, ap, single=True)[0]
        else:
            a.show = inspection_query(a.show, ap)
        if not a.show:
            ap.error("--show needs a catalog ID or pricing link")
        if "://" in a.show:
            ap.error("Use a GitHub model page, CLI pricing link or single-model estimate. For comparisons use estimate_text.py.")
    if a.tool_name and not a.show:
        ap.error("--tool-name requires --show, e.g. --show bing/reverse-image --tool-name")
    if a.json and not (a.show or a.search or a.type or a.free_only or a.price_sort):
        ap.error('--json requires --show or a search filter, e.g. --search "web search" --json')
    if a.limit is None:
        a.limit = 20
    if a.limit < 1:
        ap.error("--limit must be positive")
    if a.free_only and a.show and not a.show.casefold().endswith(":free") and not TOOL_NAME.fullmatch(a.show):
        ap.error("--free-only requires an exact --show ID ending in :free")
    if a.show:
        subset = remote_free_index() if a.remote and not a.tool_name and a.show.endswith(":free") else None
        index = subset
        model = None
        if subset:
            model = next((row for row in subset["models"] if row["name"] == a.show
                          and isinstance(row.get("record"), str) and row["record"].strip()), None)
        if model is None:
            # A partial snapshot may lack this ID or its record path.
            index = read_catalog("catalog/index.json", a.remote, ap)
            model = next((row for row in index["models"] if row["name"] == a.show), None)
        if model is None and TOOL_NAME.fullmatch(a.show):
            matches = [row for row in index["models"] if tool_name(row["name"]) == a.show]
            if len(matches) > 1:
                ap.error("Ambiguous MCP tool name. Use --search to list matching IDs, then --show with the exact ID.")
            model = matches[0] if matches else None
        if a.free_only and model and not model["name"].endswith(":free"):
            ap.error("--free-only requires a model ID ending in :free")
        if model is None:
            if a.show.startswith("sandbase_"):
                similar = suggest_tool_ids(a.show, index["models"], a.free_only)
                if similar:
                    ap.error("Unknown MCP tool name. Did you mean " + ", ".join(similar) + "?")
                ap.error("Unknown MCP tool name. Use the model ID from sandbase discover with --show.")
            free_id = a.show.casefold().endswith(":free")
            candidates = [row for row in index["models"] if not free_id or row["name"].endswith(":free")]
            matches = suggest_catalog_ids(a.show, candidates, index["models"])
            tip = "Did you mean " + ", ".join(matches) + "?" if matches else "Use --search to find an ID."
            if free_id and not matches:
                tip = "Use --free-only to find a :free ID."
            ap.error(f"Model not found in catalog. {tip}")
        if a.tool_name:
            if is_upcoming(model):
                ap.error("Coming soon. No callable tool in this snapshot.")
            tool = tool_name(model["name"])
            if sum(tool_name(row["name"]) == tool for row in index["models"]) != 1:
                ap.error("Ambiguous MCP tool name. Inspect the exact model ID instead.")
            print(tool)
            return
        if not isinstance(model.get("record"), str) or not model["record"].strip():
            ap.error("Missing record path in catalog/index.json. Use a complete checkout or retry with --remote.")
        rec = read_catalog(model["record"], a.remote, ap)
        try:
            check_record(index, model, rec)
        except ValueError as exc:
            ap.error(f"{exc}. Use catalog/index.json and catalog/models from the same snapshot or retry with --remote.")
        if a.field is not None:
            schema = rec.get("input_schema") or {}
            props = schema.get("properties") or {}
            if not props:
                ap.error("No parameter list in this snapshot. Remove --field to see endpoints and pricing. "
                         "Check the endpoint documentation for input fields.")
            names = {key: re.sub(r"[\s_-]+", "", key.casefold()) for key in props}
            fields = {key: props[key] for key, name in names.items() if needle in name}
            if not fields:
                close = [key for key, name in names.items() if len(needle) >= 4 and single_edit(needle, name)
                         and re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]*", key)]
                hint = f"Did you mean --field {close[0]}?" if len(close) == 1 else "Remove --field to inspect the full record."
                ap.error(f"No matching input fields. {hint}")
            print(json.dumps({"name": model["name"], "coming_soon": is_upcoming(rec) or is_upcoming(model),
                              "required": schema.get("required") or [], "fields": fields}, indent=2, ensure_ascii=False))
            return
        if a.json:
            print(json.dumps(rec, indent=2, ensure_ascii=False))
            return
        print(json.dumps({k: rec[k] for k in ("name", "type", "status", "modes", "endpoints", "pricing") if k in rec}, indent=2))
        if is_upcoming(rec) or is_upcoming(model):
            print("Coming soon. Not callable in this snapshot.")
            return
        rates = (rec.get("pricing") or {}).get("per_million_tokens") or {}
        if rec.get("type") == "embedding" and rates.get("output") == 0 and "input" in rates:
            print(f"Only input tokens are billed at USD {rates['input']} per million. Compare with --price-sort input.")
        if model.get("price", {}).get("text_tiers"):
            print("Uncached text, one tier for the whole request (USD per million tokens):")
            for start, incoming, outgoing in model["price"]["text_tiers"]:
                print(f"  From {start:,} input tokens: {incoming} input / {outgoing} output")
        schema = rec.get("input_schema") or {}
        props = schema.get("properties") or {}
        required = schema.get("required") or []
        if props:
            print("parameters:", ", ".join(f"{k}{'*' if k in required else ''}" for k in props))
        else:
            print("parameters: No parameter list in this snapshot. Check the endpoint documentation before calling it.")
        if props:
            print("Add --field NAME to show matching field definitions as JSON. Partial names work.")
        route = TRAVEL_ROUTES.get(model["name"])
        if route and {"departure_id", "arrival_id", "outbound_date"} <= props.keys():
            print(f"departure_id / arrival_id: {route}. Use a future outbound_date (YYYY-MM-DD).")
            if {"type", "return_date"} <= props.keys():
                print('For one way, set type to "2". The default round trip requires return_date.')
        if model["name"] == "alibaba-com/image-search" and {"image_url", "url"} <= props.keys():
            print("Send exactly one: image_url (public JPG or PNG up to 5 MB) or url (Alibaba.com product link).")
        if required:
            print("Required inputs:", ", ".join(required))
            for key in required:
                field = props.get(key) or {}
                line = f"  {key} · {input_type(field)}"
                array = field.get("type") == "array"
                nested = field.get("items") if array else field
                if isinstance(nested, dict) and nested.get("required"):
                    line += (" · Each item requires " if array else " · Required keys ") + ", ".join(nested["required"])
                choices = field.get("anyOf")
                if field.get("type") == "object" and choices and all(option.get("required") for option in choices):
                    line += " · Requires one of " + " / ".join(" + ".join(option["required"]) for option in choices)
                print(" · ".join([line, *input_limits(field, 12 if key in MEDIA_OPTIONS else 6)]))
                hint = media_hint(key, field, model["name"])
                if hint:
                    print("    " + hint)
        for key, field in props.items():
            if key in required:
                continue
            hint = media_hint(key, field, model["name"])
            if hint or key in MEDIA_OPTIONS or any(rule in field for rule in ("exclusiveMinimum", "exclusiveMaximum", "multipleOf")):
                label = "Additional" if hint else "Optional"
                print(" · ".join([f"{label} {key}", input_type(field), *input_limits(field, 12 if key in MEDIA_OPTIONS else 6)]))
                if hint:
                    print("    " + hint)
        for rule in model.get("input_rules", []):
            print("Input rule:", rule["en"])
        if any(key in schema for key in ("oneOf", "anyOf", "allOf")):
            print("Additional rules apply. Use --show with --json to inspect input_schema.")
        return

    text = search_text((a.search or "").strip())
    exact_platform = re.match(r'platform:"([^"]+)"(?:\s+|$)', text, re.IGNORECASE)
    # Resolve only standalone aliases here so "谷歌地图 评论" stays a task query.
    platform_name = exact_platform[1] if exact_platform else PLATFORM_ALIASES.get(text.casefold())
    if exact_platform:
        text = text[exact_platform.end():]
    elif platform_name:
        text = ""
    words = text.casefold().split()
    if a.search is not None and not words and not platform_name:
        ap.error("--search needs at least one word")
    amazon = re.fullmatch(r"(?:亚马逊|amazon)(商品搜索|商品详情|商品评论|商品评价|评论|评价)", "".join(words))
    if amazon:
        task = amazon[1]
        words = [task if task.startswith("商品") else "商品" + task, "vendor:amazon"]
    vendor_slug = re.fullmatch(r"vendor:([a-z0-9][a-z0-9._-]*)", words[-1]) if words else None
    if vendor_slug:
        words.pop()
    # Keep the task in "free search API" and its Chinese equivalents.
    phrase = " ".join(words)
    heading = re.fullmatch(r"(?:# )?(.+ api( \([a-z0-9._:/-]+\))?: (?:availability|pricing, parameters and code examples))", phrase)
    if heading:
        words = []
    elif re.fullmatch(r"exa *(?:search *(?:apis?|接口)|(?:网页|网络|联网)?搜索 *(?:apis?|接口)?)", phrase):
        words = ["exa/search"]
    elif re.fullmatch(r"(?:web search(?: apis?)?|(?:网页|网络|联网)搜索 *(?:apis?|接口))", phrase):
        words = ["网页搜索"]
    elif (data_task := re.sub(r" *(?:apis?|接口)$", "", phrase)) in DATA_QUERIES:
        words = [data_task]
    allowance = (re.fullmatch(r"free (data|search|web search) apis?", phrase)
                 or re.fullmatch(r"免费 *(数据|搜索|网页搜索) *(?:apis?|接口)", phrase))
    if allowance:
        task = {"数据": "data", "搜索": "search", "网页搜索": "web search"}.get(allowance[1], allowance[1])
        words = ["free", "api"] + ([] if task == "data" else task.split())
    # A shared API allowance is independent of :free model IDs.
    quota_api = False
    # Normalize whole allowance phrases without consuming vendor or task terms.
    words = re.sub(r"(^| )(?:free (?:apis? (?:quota|allowance)|(?:quota|allowance)(?: apis?)?)|免费 *(?:(?:apis?|接口) *(?:额度|配额)|(?:额度|配额)(?: *(?:apis?|接口))?))(?= |$)", r"\1免费额度", " ".join(words), count=1).split()
    # Allow a task directly after the quota phrase, e.g. 抖音免费接口评论.
    if len(words) == 1 and "免费" in words[0]:
        for task in API_TASKS:
            prefix = words[0][:-len(task)]
            if words[0].endswith(task) and prefix.endswith(QUOTA_TERMS):
                words = [prefix, task]
                break
    for i, token in enumerate(words):
        if token in QUOTA_TERMS:
            del words[i]
        elif token in ("free", "免费") and i + 1 < len(words) and words[i + 1] in ("api", "apis", "接口"):
            del words[i:i + 2]
        else:
            # Split a compact query only when the vendor is known. Preserve literal catalog IDs.
            if "免费" not in token:
                continue
            platform = next((key for key in PLATFORMS
                             if any(token in (key + term, term + key) for term in QUOTA_TERMS)), None)
            if not platform:
                continue
            words[i] = platform
        quota_api = True
        break
    # Video transcripts are distinct from audio models and non-video transcripts.
    video_phrase = re.sub(r"^(?:提取 *|extract )", "", phrase)
    video_phrase = re.sub(r" *(?:apis?|接口)$", "", video_phrase)
    video_phrase = re.sub(r"^transcribe (?:a |an )?([^ ]+ )?videos?$", r"\g<1>video transcript", video_phrase)
    video_platform = re.match(r"(抖音|douyin|快手|kuaishou|小红书|xiaohongshu|哔哩哔哩|b站|bilibili|油管|youtube|tiktok|vimeo) *", video_phrase)
    video_action = video_phrase[video_platform.end():] if video_platform else video_phrase
    if phrase.startswith("提取") and video_action in ("文案", "视频文案"):
        video_action = "文案提取"
    video_task = re.fullmatch(
        r"视频转文字|视频转写|视频转录|(?:视频)?(?:提取字幕|字幕提取|字幕)|(?:视频)?(?:提取文案|文案提取)|video to text|"
        r"(?:extract )?(?:video )?(?:subtitles?|captions?)|video transcripts?", video_action)
    # Leave bare English tags such as "subtitles" available to video editing models.
    if re.fullmatch(r"subtitles?|captions?", phrase) and not (platform_name or vendor_slug):
        video_task = None
    if video_task and (not video_platform or not (platform_name or vendor_slug)):
        if video_platform:
            prefix = video_platform[1]
            platform_name = PLATFORMS.get(prefix, prefix)
        words = []
    else:
        video_task = None
    # Platform links prefill the vendor. Accept the same task with or without a space.
    if not quota_api and not platform_name and not vendor_slug:
        compact = "".join(words)
        for alias, vendor in PLATFORMS.items():
            for prefix in (alias, vendor):
                if compact.startswith(prefix) and compact[len(prefix):] in API_TASKS:
                    platform_name = vendor
                    words = [compact[len(prefix):]]
                    break
            if platform_name:
                break
    scoped_task = quota_api or bool(platform_name or vendor_slug)
    # Match the browser catalog without rewriting IDs or unscoped keywords.
    if scoped_task and words and words[-1] in ("comment", "comments"):
        words[-1] = "评论"
    api_tasks = [word for word in words if scoped_task and word in API_TASKS]
    words = [PLATFORMS.get(word, word) for word in words if not scoped_task or word not in API_TASKS]
    # Only split known family/task pairs, never arbitrary IDs.
    expanded = []
    for word in words:
        family = next((key for key in FAMILIES if word.startswith(key) and word[len(key):] in TASK_ALIASES), None)
        if family:
            expanded.extend((family, word[len(family):]))
        else:
            expanded.append(word)
    words = expanded
    # Split only known tasks so a literal ID containing "free" stays searchable.
    free_only = a.free_only or any(word.endswith(":free") for word in words)
    keywords = []
    free_llm = False
    skip_until = 0
    for i, word in enumerate(words):
        if i < skip_until:
            continue
        if word in {"免费大模型", "免费语言模型", "免费llm", "免费llms"}:
            free_only = free_llm = True
            continue
        if word in {"free", "免费"}:
            following = words[i + 1:i + 3]
            if following and following[0] in {"llm", "llms", "大模型", "语言模型"}:
                free_only = free_llm = True
                skip_until = i + 2
                continue
            if following in (["chat", "model"], ["chat", "models"], ["language", "model"], ["language", "models"]):
                free_only = free_llm = True
                skip_until = i + 3
                continue
        if word.startswith("免费") and word[2:] in TASK_ALIASES:
            free_only = True
            keywords.append(word[2:])
        elif word in {"免费模型", "免费", ":free"}:
            free_only = True
        elif word == "free" and i + 1 < len(words) and words[i + 1] in {"model", "models", "chat"}:
            free_only = True
        elif i and ((words[i - 1] == "free" and word in {"model", "models"})
                    or (words[i - 1] == "免费" and word == "模型")):
            continue
        else:
            keywords.append(word)
    # In "Hunyuan 3D modeling" the family and task share a single 3D token.
    hunyuan = re.fullmatch(r"(?:腾讯混元|混元|hunyuan)(?:3d)?"
                           r"(3d建模|3dmodell?ing|图生3d|图片转3d|文生3d|image-to-3d|text-to-3d|imageto3d|textto3d)",
                           "".join(keywords))
    if hunyuan:
        keywords = ["hunyuan3d", "3d-modeling"]
        if hunyuan[1].startswith(("图生", "图片转", "image")):
            keywords.append("image-to-3d")
        if hunyuan[1].startswith(("文生", "text")):
            keywords.append("text-to-3d")
    words = task_phrases(keywords)
    if "free" in words and any(word in LLM_CAPABILITIES for word in words):
        free_only = True
        words = [word for word in words if word != "free"]
        keywords = [word for word in keywords if word != "free"]
    subset = remote_free_index() if free_only and a.remote else None
    index = subset or read_catalog("catalog/index.json", a.remote, ap)
    rows = index["models"]
    if heading:
        rows = [row for row in rows if catalog_heading(row, bool(heading[2])) == heading[1]]
    platform_tip = ""
    variants = set()
    if platform_name:
        names = {row["vendor"] for row in rows}
        name = platform_name
        if name not in names:
            name = " ".join(name.split())
        if name not in names:
            key = name.casefold()
            target = PLATFORM_ALIASES.get(key, key)
            choices = sorted(label for label in names if label.casefold() == target)
            if len(choices) == 1:
                name = choices[0]
            elif choices:
                platform_tip = "Use an exact platform name: " + " or ".join(f'platform:"{label}"' for label in choices) + "."
            elif not free_only:
                platform_tip = "Platform not found. Check the name or remove the platform filter."
        if exact_platform and name in names:
            variants = {v for v in names if v != name and v.casefold() == name.casefold() and '"' not in v}
        rows = [row for row in rows if row["vendor"] == name or row["vendor"] in variants]
    if vendor_slug:
        rows = [row for row in rows if row["name"].casefold().startswith(vendor_slug[1] + "/")]
    terms = [TASK_ALIASES.get(word, word) for word in words]
    for word in words:
        if word in FAMILIES:
            rows = [row for row in rows if row["name"].casefold().startswith(FAMILIES[word])]
    shopping = SHOPPING_TASKS.keys() & set(terms)
    required_types = {TASK_TYPES[word] for word in words if word in TASK_TYPES}
    required_types.update(OUTPUT_TYPES[term] for term in terms if term in OUTPUT_TYPES)
    capabilities = {LLM_CAPABILITIES[word] for word in words if word in LLM_CAPABILITIES}
    if capabilities:
        rows = [row for row in rows if not is_upcoming(row) and capabilities.issubset(row["tags"])]
    if free_llm:
        required_types.add("llm")
    if quota_api or api_tasks or video_task:
        required_types.add("api")
    task_types = required_types.copy()
    if a.type == "multimodal":
        media = {"image", "video", "audio"}
        rows = [row for row in rows if row["type"] in media]
        if task_types - media:
            required_types.add(a.type)
    elif a.type:
        required_types.add(a.type)
    if len(required_types) > 1:
        rows = []
    elif required_types:
        rows = [r for r in rows if r["type"] in required_types]
    if free_only:
        rows = [row for row in rows if row["name"].endswith(":free")]
        print("Only :free IDs in this snapshot. Check live pricing and eligibility before use.", file=sys.stderr)
    if quota_api:
        rows = [row for row in rows if not is_upcoming(row)
                and (row.get("price") or {}).get("free_quota") is True]
        print("Shared data API allowance in this snapshot. Check sandbase balance before use. Extra calls may be billed.", file=sys.stderr)
    if video_task:
        rows = [r for r in rows if not r["name"].endswith("-result")
                and re.search(r"video (?:transcript|caption|subtitle)", (r["name"].split("/")[-1] + " " +
                              r.get("display_name", "")).casefold().replace("-", " "))]
    if api_tasks:
        # Descriptions can mention comments or followers as metrics on unrelated endpoints.
        def matches_task(row):
            endpoint = row["name"].rsplit("/", 1)[-1].casefold()
            label = (endpoint + " " + row.get("display_name", "").casefold()).replace("-", " ")
            if "评论" in api_tasks or "视频评论" in api_tasks:
                # Comment analytics and permission checks do not return comment threads.
                if (any(term in label for term in API_TASKS["评论热词"]) or
                        re.search(r"(?:^|-)(?:stats|metrics|config|likers|reactions|translate|allow|count|open)(?:-|$)", endpoint)):
                    return False
            return all(any(term in label for term in API_TASKS[task]) for task in api_tasks)
        rows = [row for row in rows if matches_task(row)]
    if not free_only and "free" in keywords:
        print("Keyword matches may be paid. Search for free LLMs or free API to filter by eligibility.", file=sys.stderr)
    candidates = [r for r in rows if r["vendor"] not in variants] if variants else rows
    if words:
        query = " ".join(keywords)
        if quota_api and any(row["type"] == "api" and (row.get("vendor") or "").casefold() == query
                             for row in index["models"]):
            rows = [row for row in rows if (row.get("vendor") or "").casefold() == query]
        # A compatible API in the description need not be the provider.
        if not vendor_slug and "embedding" in task_types and len(terms) == 2:
            provider = next((term for term in terms if term != "embedding"), None)
            if provider:
                owned = [row for row in rows if row["name"].casefold().startswith(provider + "/")]
                if owned:
                    if variants:
                        owners = {row["vendor"] for row in owned}
                        owned.extend(r for r in rows if r["vendor"] not in owners)
                    rows = owned
        phrase = " ".join(terms)

        data_key = "-".join(terms)
        data_label = data_key.replace("-", " ") if data_key in DATA_QUERIES.values() else ""
        primary = {data_label, data_label + "s", data_label + " search", "latest " + data_label + "s"}
        by_tool = TOOL_NAME.fullmatch(query)
        match_exa = "exa" in words

        def rank(row):
            name = row["name"].casefold()
            title = (row.get("display_name") or "").casefold()
            if by_tool:
                return 0 if tool_name(name) == query else None
            if query in (name, title):
                return 0
            tags = [tag.casefold() for tag in row["tags"]]
            if name.endswith("/video-dubbing"):
                tags.append("dubbing")
            if name.endswith("/stem-separation"):
                tags.append("stem-separation")
            if "segmentation" in tags:
                tags.append("image-segmentation")
            if name.endswith("/outpaint"):
                tags.append("image-outpaint")
            if any(term in TAGGED_TASKS and term not in tags for term in terms):
                return None
            if "multiview-to-3d" in terms and "multiview-to-3d" not in tags:
                return None
            if "3d-modeling" in terms:
                if (not {"image-to-3d", "text-to-3d", "multiview-to-3d"}.intersection(tags)
                        or {"character-animation", "part-segmentation"}.intersection(tags)):
                    return None
                tags.append("3d-modeling")
            if row["type"] == "embedding":
                tags.append("embedding")
            if row["type"] in {"image", "video"} and "upscale" in name.split("/") and "upscaling" not in tags:
                tags.append("upscaling")
            if "google-maps/reviews" in terms and name != "google-maps/reviews":
                return None
            for task in shopping:
                if task == "product-reviews" and name == "etsy/reviews":  # Storefront feedback
                    return None
                if ((task == "product-search" and name == "channel3/search") or
                        ("ecommerce" in tags and name.endswith(SHOPPING_TASKS[task]))):
                    tags.append(task)
                if task not in tags:
                    return None
            if "remove-background" in terms and "remove-background" not in tags:
                if not (name.endswith(("/remove-bg", "/remove-background")) or "remove background" in title):
                    return None
                tags.append("remove-background")
            if "image-source-search" in terms:
                if name not in IMAGE_SOURCES:
                    return None
                tags.append("image-source-search")
            if "product-image-search" in terms:
                if name not in PRODUCT_IMAGES:
                    return None
                tags.append("product-image-search")
            if name in IMAGE_LOOKUPS:
                tags.append("reverse-image-search")
            if "reverse-image-search" in terms and "reverse-image-search" not in tags:
                return None
            fields = [name, title, row["vendor"], row["description"], *tags]
            text = " ".join(fields).casefold()
            # Keep Exa distinct from "exact phrase" and "example".
            if match_exa and not re.search(r"(?<![a-z0-9])exa(?![a-z0-9])", text):
                return None
            if query == row["vendor"].casefold() or query == name.replace("/", " ").replace("-", " "):
                return 0
            if phrase.replace(" ", "-") in tags:
                return 1
            matches = all(word in MEDIA_CATEGORIES or word in text or term in text or term.replace("-", " ") in text
                          for word, term in zip(words, terms))
            if data_label and row["type"] == "api" and (matches or query in text or phrase in text):
                # Rank the endpoint itself above provider names and incidental description matches.
                label = title.removeprefix(row["vendor"].casefold() + " ").replace("-", " ")
                endpoint = name.rsplit("/", 1)[-1].replace("-", " ")
                # The Census endpoint only accepts US addresses.
                if data_label == "geocode" and name == "geocoding-geo-census/geocode":
                    return 2
                if label in primary or endpoint in primary:
                    return 1
                return 2 if data_label in label or data_label in endpoint else 3
            if matches and any(term in tags for term in terms):
                return 1
            if query in text or phrase in text:
                return 2
            if matches:
                return 3
            return None

        groups = [[], [], [], []]
        for row in rows:
            score = rank(row)
            if score is not None:
                groups[score].append(row)
        rows = [row for group in groups for row in group]
    # Count other spellings after filtering, without mixing them into the exact results.
    alternatives = {}
    if variants:
        for row in rows:
            vendor = row["vendor"]
            if vendor in variants and (not a.price_sort or unit_price(row, a.price_sort) is not None):
                alternatives[vendor] = alternatives.get(vendor, 0) + 1
        rows = [r for r in rows if r["vendor"] not in variants]
        if alternatives:
            options = ", ".join(f'platform:"{vendor}" ({count})' for vendor, count in sorted(alternatives.items()))
            if rows:
                print(f"Also listed under {options}.", file=sys.stderr)
            else:
                platform_tip = f"Keep the filters and change the platform spelling to {options}."
    if a.price_sort:
        priced = [(unit_price(row, a.price_sort), row) for row in rows]
        comparable = [(price, row) for price, row in priced if price is not None]
        rows = [row for _, row in sorted(comparable, key=lambda pair: pair[0])]
        sources = []
        if link_sort_source:
            sources.append(link_sort_source)
        if sort_from_flag:
            sources.append("--price-sort")
        if a.json and not (a.search or a.type or a.free_only):
            sources.append("--json")
        remove_sort = "Remove " + " and ".join(sources)
        target = "the matching result" if len(priced) == 1 else f"all {len(priced)} matching results"
        restore_prices = f"{remove_sort} to see {target} without comparing prices."
        unit = "call" if a.price_sort == "call" else f"million {a.price_sort} tokens"
        if a.price_sort != "call" and any(row["price"].get("text_tiers") for row in rows):
            print("Sorted by base rates. Longer inputs can change the rate for the entire request.", file=sys.stderr)
        print(f"Lowest USD per {unit} first. Excluded {len(priced) - len(rows)} unavailable or missing this unit price.",
              file=sys.stderr)
        if rows and len(rows) < len(priced):
            print(restore_prices, file=sys.stderr)
    if not rows:
        suggested_ids = []
        types = ", ".join(sorted({row["type"] for row in index["models"]}))
        tip = "List all :free IDs with --free-only alone." if free_only else "Try fewer words or remove --type."
        if platform_tip:
            tip = platform_tip
        elif quota_api and free_only:
            tip = "Search for free API without --free-only or :free. These are separate limits."
        elif len(task_types) > 1:
            tip = "These tasks require different types. Search for one task at a time."
        elif len(required_types) > 1:
            tip = f"This task requires --type {next(iter(task_types))}. Change or remove --type."
        elif a.price_sort and priced and all(is_upcoming(row) for _, row in priced):
            tip = "These matches are not available yet. " + restore_prices
        elif a.price_sort and priced and all(row["type"] == "embedding" and unit_price(row, "input") is not None
                                            for _, row in priced):
            tip = "These embeddings are billed by input tokens."
            if link_sort_source:
                tip += f" In the shared link, change sort={a.price_sort} to sort=input."
            if sort_from_flag:
                tip += f" Replace --price-sort {a.price_sort} with --price-sort input."
        elif a.price_sort and priced:
            tip = restore_prices
        else:
            similar = []
            if len(words) == 1 and words[0].startswith("sandbase_"):
                similar = suggest_tool_ids(words[0], candidates, free_only)
            elif len(words) == 1 and "/" in words[0]:
                similar = suggest_catalog_ids(words[0], candidates, index["models"])
            if similar:
                price_hint = ""
                if a.price_sort:
                    comparable_ids = {row["name"] for row in candidates
                                      if row["name"] in similar and unit_price(row, a.price_sort) is not None}
                    if comparable_ids:
                        similar = [name for name in similar if name in comparable_ids]
                    else:
                        price_hint = f" {remove_sort} to see the suggested IDs."
                suggested_ids = similar
                tip = "Did you mean " + ", ".join(similar) + "?" + price_hint
        if free_only and a.type == "api":
            tip += (" The :free suffix does not indicate data API quota eligibility."
                    " After signing in, check free_api_quota.remaining with sandbase balance --json.")
        scope = "Free index" if subset else "Catalog"
        reason = "No comparable prices." if a.price_sort and priced else "No matches."
        print(f"{reason} {tip} {scope} types: {types or 'none'}", file=sys.stderr)
    if a.json:
        # Keep the snapshot date and pre-limit match count alongside the displayed results.
        models = []
        for row in rows[:a.limit]:
            model = {key: row[key] for key in ("name", "display_name", "type", "vendor") if key in row}
            if is_upcoming(row):
                model["status"] = "coming_soon"
            else:
                model["price"] = comparable_price(row)
            models.append(model)
        page = {"generated_at": index["generated_at"], "matched": len(rows),
                "count": len(models), "models": models}
        if alternatives:
            page["platform_alternatives"] = alternatives
        if not rows:
            # Suggestions are not matches and never select a model for the caller.
            page.update(hint=tip, suggested_ids=suggested_ids)
        print(json.dumps(page, indent=2, ensure_ascii=False))
        return
    label = "free IDs" if subset else "capabilities"
    print(f"{len(rows)} of {index['count']} {label} (catalog {index['generated_at']})")
    visible = rows[: a.limit]
    reference = next((r for r in visible if not is_upcoming(r)
                      and comparable_price(r).get("usd_reference") is not None), None)
    if reference:
        print("usd_reference is an estimate. "
              f"Check the billing rules with --show {reference['name']}.", file=sys.stderr)
    width = min(40, max((len(r["name"]) for r in visible), default=0))
    for r in visible:
        detail = search_detail(r)
        print(f"  {r['name']:<{width}} {r['type']:<6} {detail}")


if __name__ == "__main__":
    main()
