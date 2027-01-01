# Twitter API: 41 endpoints with pricing and code examples

Call 41 Twitter endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Twitter in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Twitter%22) · Add keywords or filter by type and price. No API key required.

[View 6 endpoints with a shared daily allowance](../browse/free-quota.md#quota-twitter) · [Check remaining calls](https://sandbaseai.github.io/cli/api-quota/)

| Endpoint | What it does | Price |
|---|---|---|
| [`twitter/account-status`](../models/twitter/account-status.md) | Look up the status of an X (Twitter) username to verify if the account is active, suspended, protected, or nonexistent. | variable (reference: $0.00049) |
| [`twitter/bulk/tweet-search`](../models/twitter/bulk/tweet-search.md) | Scrape X (Twitter) tweets from search queries, profiles, lists, and tweet URLs at scale. | variable (reference: $0.0006) |
| [`twitter/community-media`](../models/twitter/community-media.md) | Get posts from the Media tab of a public X community using its URL. | variable (reference: $0.0007) |
| [`twitter/community-notes`](../models/twitter/community-notes.md) | Look up the community note attached to any public X (Twitter) post using its URL. Returns whether a note exists, the note text, cited… | variable (reference: $0.00049) |
| [`twitter/follower-ids`](../models/twitter/follower-ids.md) | List numeric account IDs for users following a specified public X (Twitter) account using their username. | variable (reference: $0.0012) |
| [`twitter/following-ids`](../models/twitter/following-ids.md) | List the numeric user IDs of accounts followed by a public X (Twitter) profile. Accepts a username and returns up to 5,000 IDs per page… | variable (reference: $0.0012) |
| [`twitter/hashflags`](../models/twitter/hashflags.md) | List active and scheduled Twitter hashflags along with their custom emoji icons and campaign date ranges. Requires no input parameters. | variable (reference: $0.0003) |
| [`twitter/hidden-replies`](../models/twitter/hidden-replies.md) | List replies that the author hid on any public X post by providing the target post URL. | variable (reference: $0.0007) |
| [`twitter/highlights`](../models/twitter/highlights.md) | Get posts featured in the Highlights tab of an X (Twitter) profile by handle. Includes full text, engagement metrics, media, and timestamps. | variable (reference: $0.0012) |
| [`twitter/job`](../models/twitter/job.md) | Get detailed information about a specific job post on Twitter (X) using its job URL or numeric identifier. | variable (reference: $0.0003) |
| [`twitter/list`](../models/twitter/list.md) | Get metadata, ownership details, and follower counts for a public X (Twitter) list using its numeric ID. | variable (reference: $0.0007) |
| [`twitter/place`](../models/twitter/place.md) | Get location metadata for an X (Twitter) place using its 16-character place ID. Returns the location name, full address string, place… | variable (reference: $0.0003) |
| [`twitter/places`](../models/twitter/places.md) | Search Twitter places by name to retrieve matching cities, regions, and landmarks along with their location identifiers and geographic… | variable (reference: $0.0021) |
| [`twitter/post-comments`](../models/twitter/post-comments.md) | Get the latest comments for an X (Twitter) post identified by tweet ID, with cursor pagination. Use it to review recent discussion on a… | $0.014286 per call |
| [`twitter/post-detail`](../models/twitter/post-detail.md) | Get the full detail of an X (Twitter) post identified by its tweet ID. Use it to inspect a known post after finding it through search, a… | $0.014286 per call |
| [`twitter/search`](../models/twitter/search.md) | Search X (Twitter) by keyword across top, latest, media, people, or list result modes with cursor pagination. Use it to find public… | $0.014286 per call |
| [`twitter/similar-accounts`](../models/twitter/similar-accounts.md) | List accounts that X recommends as similar to a specified public profile by username. | variable (reference: $0.0012) |
| [`twitter/space`](../models/twitter/space.md) | Get metadata and audience metrics for an X (Twitter) Space using its URL or ID, including host profiles, speaker rosters, timestamps, and… | variable (reference: $0.0012) |
| [`twitter/trend-locations`](../models/twitter/trend-locations.md) | List all geographical locations where X (Twitter) tracks trending topics, including cities, countries, and global regions. Requires no… | variable (reference: $0.0007) |
| [`twitter/user-articles`](../models/twitter/user-articles.md) | List long-form articles posted by a specific Twitter user along with engagement metrics and preview text using their account handle. | variable (reference: $0.0012) |
| [`twitter/user-detail`](../models/twitter/user-detail.md) | Get an X (Twitter) user profile identified by its numeric Rest ID. Use it to review a known account before monitoring its posts or… | $0.014286 per call |
| [`twitter/user-lists`](../models/twitter/user-lists.md) | Retrieve public lists owned by an X (Twitter) user or lists where the account is included as a member. | variable (reference: $0.0012) |
| [`twitter/user-posts`](../models/twitter/user-posts.md) | Get posts published by an X (Twitter) user identified by Rest ID, with cursor pagination. Use it to browse a known account's timeline or… | $0.014286 per call |
| [`twitter/user-reposts`](../models/twitter/user-reposts.md) | List tweets reposted by a specified Twitter account in reverse chronological order. Returns original tweet details, author information,… | variable (reference: $0.0012) |
| [`twitter/user-subscriptions`](../models/twitter/user-subscriptions.md) | List the accounts that a public X (Twitter) user subscribes to by providing their username. | variable (reference: $0.0012) |
| [`twitter/web-v2/post-comments`](../models/twitter/web-v2/post-comments.md) | Retrieve the threaded reply conversation for a specific post, ranked by relevance. Requires a post ID and supports cursor-based pagination. | $0.02 per call |
| [`twitter/web-v2/search-timeline`](../models/twitter/web-v2/search-timeline.md) | Search posts, users, or lists on Twitter by keyword and category type. | $0.02 per call |
| [`twitter/web-v2/tweet-detail`](../models/twitter/web-v2/tweet-detail.md) | Get comprehensive data and engagement metrics for an individual post using its unique ID. | $0.02 per call |
| [`twitter/web-v2/user-media`](../models/twitter/web-v2/user-media.md) | Get photos and videos posted by a specific Twitter account using their username or user ID. Returns post metadata, media links, and… | $0.02 per call |
| [`twitter/web/latest-post-comments`](../models/twitter/web/latest-post-comments.md) | Returns recent replies and comment timelines for a specific post using its tweet ID, with cursor support for multi-page results. | $0.001 per call |
| [`twitter/web/post-comments`](../models/twitter/web/post-comments.md) | Returns comment threads and replies under a specified tweet. Provide a tweet ID and paginate through conversations using cursor values. | $0.001 per call |
| [`twitter/web/retweet-user-list`](../models/twitter/web/retweet-user-list.md) | Returns a list of users who reposted a specific post using its tweet ID, including follower counts, media counts, and user identifiers. | $0.001 per call (free daily quota) |
| [`twitter/web/search-timeline`](../models/twitter/web/search-timeline.md) | Search Twitter / X posts by keyword and get tweets with text, author, time and engagement counts (likes, retweets, replies, views).… | $0.001 per call (free daily quota) |
| [`twitter/web/trending`](../models/twitter/web/trending.md) | Get trending topics on Twitter / X by country: trend names with their category context, for the United States, Japan, India, the UK and… | $0.001 per call (free daily quota) |
| [`twitter/web/tweet-detail`](../models/twitter/web/tweet-detail.md) | Get a single tweet (X post) by ID: full text, author, media, and like, retweet, reply, quote, bookmark and view counts. | $0.001 per call (free daily quota) |
| [`twitter/web/user-followers`](../models/twitter/web/user-followers.md) | Retrieves follower profiles for a specified Twitter (X) account, including follower counts and verification statuses. Supports pagination. | $0.001 per call |
| [`twitter/web/user-followings`](../models/twitter/web/user-followings.md) | Returns a list of accounts followed by a specified Twitter (X) user. Results provide follower counts, friend counts, media statistics, and… | $0.001 per call |
| [`twitter/web/user-media`](../models/twitter/web/user-media.md) | Returns media posts and timeline items for a specified user profile, queried by screen name or user ID. Supports cursor-based pagination… | $0.001 per call |
| [`twitter/web/user-post-tweet`](../models/twitter/web/user-post-tweet.md) | Returns posts and tweets from a specified Twitter (X) user timeline. Users can be identified by either their screen name or numeric user… | $0.001 per call (free daily quota) |
| [`twitter/web/user-profile`](../models/twitter/web/user-profile.md) | Get a Twitter / X user profile by screen name or user ID: name, bio, follower and following counts, post and media counts, verification… | $0.001 per call (free daily quota) |
| [`twitter/web/user-tweet-replies`](../models/twitter/web/user-tweet-replies.md) | Returns a timeline of replies posted by a specific Twitter user. Filter by username and paginate through responses using cursor tokens. | $0.001 per call |

## Quick start

[Preview `twitter/account-status` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=twitter%2Faccount-status) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "twitter/account-status", "username": "nasa"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
