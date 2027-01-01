# X (Twitter) API: 29 endpoints with pricing and code examples

Call 29 X (Twitter) endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search X (Twitter) in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22X%20%28Twitter%29%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price |
|---|---|---|
| [`twitter/article`](../models/twitter/article.md) | Get a public X long-form article from its wrapper post URL, including its author, engagement, cover image, and structured content blocks. | variable (reference: $0.00054) |
| [`twitter/community`](../models/twitter/community.md) | Fetch a Twitter/X community's public details (name, description, member count, join policy) by URL. | variable (reference: $0.0001) |
| [`twitter/community-moderators`](../models/twitter/community-moderators.md) | Moderators of an X Community by community ID, with profile details and cursor pagination. | variable (reference: $0.0036) |
| [`twitter/community-tweets`](../models/twitter/community-tweets.md) | List recent tweets posted in a Twitter/X community by URL. | variable (reference: $0.00045) |
| [`twitter/followers`](../models/twitter/followers.md) | Fetch the follower list of any public X (Twitter) account by username with cursor pagination. Limit is a per-page maximum and a native… | variable (reference: $0.00045) |
| [`twitter/following`](../models/twitter/following.md) | List the accounts a public X (Twitter) account follows by username with cursor pagination. Limit is a per-page maximum; follow the… | variable (reference: $0.00045) |
| [`twitter/search-communities`](../models/twitter/search-communities.md) | Search X (Twitter) communities by keyword and get their id, name, topic, and member count with cursor pagination. This is how you find a… | variable (reference: $0.0011) |
| [`twitter/search-users`](../models/twitter/search-users.md) | Search X (Twitter) accounts by keyword - the People tab of X search. Matches handles, display names, and profile bios, and returns… | variable (reference: $0.00054) |
| [`twitter/thread`](../models/twitter/thread.md) | Resolve the linear self-thread containing an X (Twitter) post, from its root through the author's linked continuations. This excludes… | variable (reference: $0.00269) |
| [`twitter/trends`](../models/twitter/trends.md) | Get current X (Twitter) trends for worldwide, a country, or a city in X ranking order, including the resolved location. | variable (reference: $0.0001) |
| [`twitter/tweet`](../models/twitter/tweet.md) | Fetch a single Twitter/X tweet by URL with its full text and engagement counts (likes, retweets, replies, quotes, bookmarks, views). | variable (reference: $0.00022) |
| [`twitter/tweet-quotes`](../models/twitter/tweet-quotes.md) | Quote tweets of a post by tweet ID, newest first, with optional time range and cursor pagination. | variable (reference: $0.003) |
| [`twitter/tweet-transcript`](../models/twitter/tweet-transcript.md) | Extract the spoken transcript from a Twitter/X video tweet by URL. | variable (reference: $0.0012) |
| [`twitter/tweets-by-ids`](../models/twitter/tweets-by-ids.md) | Look up several tweets at once by a comma-separated list of tweet IDs, with text, author and engagement counts. | variable (reference: $0.0075) |
| [`twitter/user-mentions`](../models/twitter/user-mentions.md) | Recent tweets that mention a user by username, with optional time range and cursor pagination. | variable (reference: $0.003) |
| [`twitter/verified-followers`](../models/twitter/verified-followers.md) | Verified (blue check) followers of a user by numeric user ID, with profile details and cursor pagination. | variable (reference: $0.006) |
| [`twitter/web/check-follow`](../models/twitter/web/check-follow.md) | Check follow on Twitter. Returns the platform data as structured JSON. | $0.001 per call |
| [`twitter/web/check-retweet`](../models/twitter/web/check-retweet.md) | Check retweet on Twitter. Returns the platform data as structured JSON. | $0.001 per call |
| [`twitter/web/community-info`](../models/twitter/web/community-info.md) | Get community info on Twitter. Returns the platform data as structured JSON. | $0.001 per call |
| [`twitter/web/community-members`](../models/twitter/web/community-members.md) | Get community members (no pagination) on Twitter. Returns the platform data as structured JSON. | $0.001 per call |
| [`twitter/web/community-timeline`](../models/twitter/web/community-timeline.md) | Get community timeline on Twitter. Returns the platform data as structured JSON. | $0.001 per call |
| [`twitter/web/list-followers`](../models/twitter/web/list-followers.md) | Get list followers on Twitter. Returns the platform data as structured JSON. | $0.001 per call |
| [`twitter/web/list-members`](../models/twitter/web/list-members.md) | Get list members on Twitter. Returns the platform data as structured JSON. | $0.001 per call |
| [`twitter/web/list-timeline`](../models/twitter/web/list-timeline.md) | Get list timeline on Twitter. Returns the platform data as structured JSON. | $0.001 per call |
| [`twitter/web/search-communities`](../models/twitter/web/search-communities.md) | Search communities on Twitter. Returns the platform data as structured JSON. | $0.001 per call |
| [`twitter/web/user-about`](../models/twitter/web/user-about.md) | Get user about profile on Twitter. Returns the platform data as structured JSON. | $0.001 per call |
| [`twitter/web/user-affiliates`](../models/twitter/web/user-affiliates.md) | Get user affiliates on Twitter. Returns the platform data as structured JSON. | $0.001 per call |
| [`twitter/web/user-live-status`](../models/twitter/web/user-live-status.md) | Check user live status on Twitter. Returns the platform data as structured JSON. | $0.001 per call |
| [`twitter/web/user-profiles-by-rest-ids`](../models/twitter/web/user-profiles-by-rest-ids.md) | Get profiles by rest ids on Twitter. Returns the platform data as structured JSON. | $0.001 per call |

## Quick start

[Preview `twitter/article` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=twitter%2Farticle) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "twitter/article", "url": "https://x.com/Decentralisedco/status/1905545699552375179"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
