# SoundCloud API: 28 endpoints with pricing and code examples

Call 28 SoundCloud endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search SoundCloud in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22SoundCloud%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price |
|---|---|---|
| [`soundcloud/artist`](../models/soundcloud/artist.md) | Look up public metadata and account statistics for a SoundCloud artist using their profile URL. | $0.002084 per run in this example (actual price may vary) |
| [`soundcloud/artist-albums`](../models/soundcloud/artist-albums.md) | List public albums released by a specific SoundCloud artist using their profile URL, numeric user ID, or track link. | $0.00575 per run in this example (actual price may vary) |
| [`soundcloud/artist-feed`](../models/soundcloud/artist-feed.md) | List chronological profile activity, including uploads and reposts, for a specified SoundCloud artist. Accepts an artist profile link, a… | $0.00575 per run in this example (actual price may vary) |
| [`soundcloud/artist-likes`](../models/soundcloud/artist-likes.md) | List tracks and playlists liked by a specific SoundCloud user, ordered with the most recent likes first. | $0.00575 per run in this example (actual price may vary) |
| [`soundcloud/artist-links`](../models/soundcloud/artist-links.md) | List the external website URLs and social media links displayed on a SoundCloud artist profile using their profile URL or numeric ID. | $0.001249 per run in this example (actual price may vary) |
| [`soundcloud/artist-playlists`](../models/soundcloud/artist-playlists.md) | List public playlists curated by a specific SoundCloud artist using their profile link or numeric ID. | $0.00575 per run in this example (actual price may vary) |
| [`soundcloud/artist-spotlight`](../models/soundcloud/artist-spotlight.md) | List pinned tracks and playlists from a SoundCloud artist profile using their profile URL or artist ID. | $0.00575 per run in this example (actual price may vary) |
| [`soundcloud/artist-top-tracks`](../models/soundcloud/artist-top-tracks.md) | Get up to 20 of an artist's most played tracks on SoundCloud using an artist profile URL, track URL, or user ID. | $0.00575 per run in this example (actual price may vary) |
| [`soundcloud/artist-tracks`](../models/soundcloud/artist-tracks.md) | List the most recent public tracks uploaded by a SoundCloud artist using their profile URL or artist ID. | $0.00575 per run in this example (actual price may vary) |
| [`soundcloud/chart-selections`](../models/soundcloud/chart-selections.md) | List curated playlist groups featured on the SoundCloud Charts page, including category titles, playlist links, and track counts. | $0.00575 per run in this example (actual price may vary) |
| [`soundcloud/comments`](../models/soundcloud/comments.md) | List public comments for a specific SoundCloud track ordered from newest to oldest. Requires a numeric track ID and supports cursor-based… | $0.00575 per run in this example (actual price may vary) |
| [`soundcloud/followers`](../models/soundcloud/followers.md) | List accounts following a specified SoundCloud artist using their profile URL, numeric ID, or track link. Returns profile metadata and… | $0.00575 per run in this example (actual price may vary) |
| [`soundcloud/following`](../models/soundcloud/following.md) | List the accounts that a specific SoundCloud user follows using a profile link, track link, or numeric user ID. | $0.00575 per run in this example (actual price may vary) |
| [`soundcloud/likers`](../models/soundcloud/likers.md) | List user accounts that liked a specific SoundCloud track in reverse chronological order. Requires a numeric track ID. | $0.00575 per run in this example (actual price may vary) |
| [`soundcloud/playlist`](../models/soundcloud/playlist.md) | Get metadata, track counts, and engagement statistics for a SoundCloud playlist using its URL. | $0.002084 per run in this example (actual price may vary) |
| [`soundcloud/playlist-likers`](../models/soundcloud/playlist-likers.md) | List accounts that liked a specific SoundCloud playlist or album, ordered from most recent to oldest. Requires a numeric playlist ID. | $0.00575 per run in this example (actual price may vary) |
| [`soundcloud/playlist-reposters`](../models/soundcloud/playlist-reposters.md) | List SoundCloud accounts that reposted a specific playlist or album, ordered from most recent to oldest. Takes a playlist identifier and… | $0.00575 per run in this example (actual price may vary) |
| [`soundcloud/related-tracks`](../models/soundcloud/related-tracks.md) | List recommended and related tracks for a given SoundCloud track ID. Returns track metadata, artist details, and engagement statistics for… | $0.00575 per run in this example (actual price may vary) |
| [`soundcloud/reposters`](../models/soundcloud/reposters.md) | List SoundCloud profiles that reposted a specific track, ordered from most recent to oldest. Requires a numeric track ID. | $0.00575 per run in this example (actual price may vary) |
| [`soundcloud/search`](../models/soundcloud/search.md) | Search tracks on SoundCloud by keyword to retrieve audio metadata, engagement metrics, and artist information. | $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) |
| [`soundcloud/search-albums`](../models/soundcloud/search-albums.md) | Search for SoundCloud albums matching a specified keyword query. Returns album metadata, track totals, artist details, and engagement… | $0.00575 per run in this example (actual price may vary) |
| [`soundcloud/search-playlists`](../models/soundcloud/search-playlists.md) | Search playlists and audio sets on SoundCloud using keyword queries. Returns playlist metadata including track counts, engagement stats,… | $0.002084–$0.006252 per run in these examples (actual price may fall outside this range) |
| [`soundcloud/search-users`](../models/soundcloud/search-users.md) | Search for SoundCloud user profiles, artists, and creators using a text query. Returns account details including follower numbers,… | $0.002084–$0.006252 per run in these examples (actual price may fall outside this range) |
| [`soundcloud/tag`](../models/soundcloud/tag.md) | List the newest public tracks on SoundCloud associated with a specific tag. Filter by tag name to retrieve track metadata, audio duration,… | $0.00575 per run in this example (actual price may vary) |
| [`soundcloud/track`](../models/soundcloud/track.md) | Get a SoundCloud track by artist and track slug with title, duration, plays, likes, reposts, comments, genre, artwork and upload date. | $0.00015 per call |
| [`soundcloud/track-playlists`](../models/soundcloud/track-playlists.md) | List public SoundCloud playlists that include a specific track ID. Returns playlist metadata, track counts, and creator details across… | $0.00575 per run in this example (actual price may vary) |
| [`soundcloud/user-comments`](../models/soundcloud/user-comments.md) | List public comments posted by a specific SoundCloud account across any track. Provide an artist profile URL, numeric user ID, or track… | $0.00575 per run in this example (actual price may vary) |
| [`soundcloud/user-reposts`](../models/soundcloud/user-reposts.md) | List tracks and playlists reposted by a specific SoundCloud user using their profile URL or user ID. | $0.00575 per run in this example (actual price may vary) |

## Quick start

[Preview `soundcloud/artist` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=soundcloud%2Fartist) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/artist", "url": "https://soundcloud.com/beabadoobee"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
