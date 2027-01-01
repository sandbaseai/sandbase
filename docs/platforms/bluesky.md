# Bluesky API: 14 endpoints with pricing and code examples

Call 14 Bluesky endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bluesky/feed-posts`](../models/bluesky/feed-posts.md) | List posts from any public Bluesky custom feed using its URL or AT-URI. Returns post text, author profiles, and engagement statistics in… | [variable (reference: $0.00282)](https://sandbaseai.github.io/cli/?model=bluesky%2Ffeed-posts#inspect) |
| [`bluesky/followers`](../models/bluesky/followers.md) | List the accounts following a Bluesky user in reverse chronological order using their handle, DID, or profile URL. | [variable (reference: $0.00197)](https://sandbaseai.github.io/cli/?model=bluesky%2Ffollowers#inspect) |
| [`bluesky/following`](../models/bluesky/following.md) | List the accounts that a specific Bluesky user follows, ordered newest first. Accepts a Bluesky handle, DID, or profile URL with optional… | [variable (reference: $0.00197)](https://sandbaseai.github.io/cli/?model=bluesky%2Ffollowing#inspect) |
| [`bluesky/post`](../models/bluesky/post.md) | Get a single Bluesky post by URL - text, author handle, like, reply, and repost counts as clean JSON. | [variable (reference: $0.0011)](https://sandbaseai.github.io/cli/?model=bluesky%2Fpost#inspect) |
| [`bluesky/post-likes`](../models/bluesky/post-likes.md) | List user accounts that liked a specific Bluesky post using its post URL or AT URI. | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=bluesky%2Fpost-likes#inspect) |
| [`bluesky/post-quotes`](../models/bluesky/post-quotes.md) | List posts that quote a specific Bluesky post using its web URL or AT Protocol URI. | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=bluesky%2Fpost-quotes#inspect) |
| [`bluesky/post-replies`](../models/bluesky/post-replies.md) | List direct replies to a Bluesky post using its URL or AT URI. Returns reply text, author details, and engagement metrics. | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=bluesky%2Fpost-replies#inspect) |
| [`bluesky/post-reposts`](../models/bluesky/post-reposts.md) | List accounts that reposted a specific Bluesky post using the post URL or URI. Returns profile details including handles, display names,… | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=bluesky%2Fpost-reposts#inspect) |
| [`bluesky/post-thread`](../models/bluesky/post-thread.md) | Retrieve a Bluesky post along with its full public reply tree using a post link or AT URI. Supports limiting the total number of returned… | [$0.00225 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=bluesky%2Fpost-thread#inspect) |
| [`bluesky/profile`](../models/bluesky/profile.md) | Get a Bluesky user's public profile by handle - display name, bio, follower and post counts as clean JSON. | [variable (reference: $0.0011)](https://sandbaseai.github.io/cli/?model=bluesky%2Fprofile#inspect) |
| [`bluesky/search`](../models/bluesky/search.md) | Search public Bluesky posts by keyword, sorted by recency or engagement rank. Returns post content, author details, and counts for likes,… | [variable (reference: $0.00282)](https://sandbaseai.github.io/cli/?model=bluesky%2Fsearch#inspect) |
| [`bluesky/search-people`](../models/bluesky/search-people.md) | Search for Bluesky user accounts matching a query term. Returns profile records with usernames, display names, bios, and identifiers. | [$0.002084–$0.02084 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=bluesky%2Fsearch-people#inspect) |
| [`bluesky/search-users`](../models/bluesky/search-users.md) | Search Bluesky user accounts by matching query terms against display names, handles, and profile bios. | [variable (reference: $0.00197)](https://sandbaseai.github.io/cli/?model=bluesky%2Fsearch-users#inspect) |
| [`bluesky/user-posts`](../models/bluesky/user-posts.md) | List a Bluesky account's recent posts (text, author handle, like, reply, and repost counts) by handle as clean JSON. | [variable (reference: $0.0011)](https://sandbaseai.github.io/cli/?model=bluesky%2Fuser-posts#inspect) |

## Quick start

[Preview `bluesky/feed-posts` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bluesky%2Ffeed-posts) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bluesky/feed-posts", "url": "https://bsky.app/profile/did:plc:z72i7hdynmk6r22z27h6tvur/feed/whats-hot"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
