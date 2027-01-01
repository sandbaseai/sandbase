# NetEase Cloud Music API: 35 endpoints with pricing and code examples

Call 35 NetEase Cloud Music endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search NetEase Cloud Music in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22NetEase%20Cloud%20Music%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price |
|---|---|---|
| [`netease-music/album-detail`](../models/netease-music/album-detail.md) | Retrieve metadata, track listings, artist details, and engagement metrics for a NetEase Cloud Music album using its album ID or URL. | $0.025001 per run in this example (actual price may vary) |
| [`netease-music/artist-bio`](../models/netease-music/artist-bio.md) | Get the detailed biography, structured profile sections, and related topic articles for an artist on NetEase Cloud Music using their… | $0.025001 per run in this example (actual price may vary) |
| [`netease-music/artist-detail`](../models/netease-music/artist-detail.md) | Get profile information and top popular songs for a NetEase Cloud Music artist using their artist ID or profile URL. | $0.025001 per run in this example (actual price may vary) |
| [`netease-music/artist-list`](../models/netease-music/artist-list.md) | List NetEase Cloud Music artists filtered by geographic region, artist type, and name initial. | $0.045 per run in this example (actual price may vary) |
| [`netease-music/artist-mvs`](../models/netease-music/artist-mvs.md) | List music videos released by a NetEase Cloud Music artist using their artist ID or profile link. | $0.045 per run in this example (actual price may vary) |
| [`netease-music/artist-ranking`](../models/netease-music/artist-ranking.md) | List the top 100 artists on NetEase Cloud Music for a selected geographic region. Accepts a target region parameter to view Chinese,… | $0.045 per run in this example (actual price may vary) |
| [`netease-music/artist-songs`](../models/netease-music/artist-songs.md) | List songs by a NetEase Cloud Music artist ordered by popularity or release time using an artist ID or profile URL. | $0.045 per run in this example (actual price may vary) |
| [`netease-music/comment-replies`](../models/netease-music/comment-replies.md) | List replies under a specific comment on a NetEase Cloud Music song using the song ID and comment ID. | $0.014395 per run in this example (actual price may vary) |
| [`netease-music/comments`](../models/netease-music/comments.md) | List comments, likes, and user details for any NetEase Cloud Music track using its song ID or URL. | $0.001–$0.02 per run in these examples (actual price may fall outside this range) |
| [`netease-music/creator-playlists`](../models/netease-music/creator-playlists.md) | List public playlists created and saved by a NetEase Cloud Music user using their user ID or profile link. The results begin with the… | $0.045 per run in this example (actual price may vary) |
| [`netease-music/digital-album-sales`](../models/netease-music/digital-album-sales.md) | Get daily rankings of best-selling digital albums and singles on NetEase Cloud Music with sales volumes and certification statuses. | $0.045 per run in this example (actual price may vary) |
| [`netease-music/episode-ranking`](../models/netease-music/episode-ranking.md) | List the top 100 podcast episodes on NetEase Cloud Music without requiring any query parameters. Returns chart positions, play counts,… | $0.045 per run in this example (actual price may vary) |
| [`netease-music/featured-playlists`](../models/netease-music/featured-playlists.md) | List editor-curated playlists from NetEase Cloud Music for all music or filtered by category. | $0.045 per run in this example (actual price may vary) |
| [`netease-music/mv-detail`](../models/netease-music/mv-detail.md) | Retrieve metadata, performance metrics, and artist information for a specific NetEase Cloud Music video using its identifier or URL. | $0.025001 per run in this example (actual price may vary) |
| [`netease-music/mv-list`](../models/netease-music/mv-list.md) | List music videos from NetEase Cloud Music with filters for artist region and video category, sorted by popularity or recency. | $0.045 per run in this example (actual price may vary) |
| [`netease-music/mv-ranking`](../models/netease-music/mv-ranking.md) | List ranked music videos from NetEase Cloud Music for all regions or a specific territory. Accepts an area filter and returns rankings,… | $0.045 per run in this example (actual price may vary) |
| [`netease-music/new-albums`](../models/netease-music/new-albums.md) | List newly released albums on NetEase Cloud Music filtered by regional market. Returns album titles, artists, record labels, release… | $0.045 per run in this example (actual price may vary) |
| [`netease-music/new-songs`](../models/netease-music/new-songs.md) | List the 100 newest featured tracks on NetEase Cloud Music filtered by geographic area. Each entry includes track names, artist details,… | $0.019022 per run in this example (actual price may vary) |
| [`netease-music/playlist`](../models/netease-music/playlist.md) | Retrieve tracks, rankings, and metadata from a NetEase Cloud Music playlist using its numeric ID or URL. | $0.001–$0.005 per run in these examples (actual price may fall outside this range) |
| [`netease-music/playlist-tags`](../models/netease-music/playlist-tags.md) | List standard playlist category tags from NetEase Cloud Music, including popularity status and sorting ranks, with an optional limit to… | $0.0045 per run in this example (actual price may vary) |
| [`netease-music/podcast-categories`](../models/netease-music/podcast-categories.md) | List podcast categories available on NetEase Cloud Music along with category identifiers, display names, and icon URLs. Accepts an… | $0.0045 per run in this example (actual price may vary) |
| [`netease-music/podcast-detail`](../models/netease-music/podcast-detail.md) | Get metadata, host information, subscriber metrics, and category details for a specific NetEase Cloud Music podcast using its ID or URL. | $0.025001 per run in this example (actual price may vary) |
| [`netease-music/podcast-episodes`](../models/netease-music/podcast-episodes.md) | List episodes for a specific NetEase Cloud Music podcast with duration, play counts, and engagement metrics using a podcast ID or link. | $0.045 per run in this example (actual price may vary) |
| [`netease-music/podcast-ranking`](../models/netease-music/podcast-ranking.md) | List the rising or most popular podcast charts from NetEase Cloud Music with heat scores and ranking history. | $0.045 per run in this example (actual price may vary) |
| [`netease-music/popular-podcasts`](../models/netease-music/popular-podcasts.md) | List popular podcasts on NetEase Cloud Music, including host details, category tags, episode counts, and play statistics. | $0.045 per run in this example (actual price may vary) |
| [`netease-music/search`](../models/netease-music/search.md) | Search NetEase Cloud Music for songs, playlists, artists, and albums using text queries. Returns matching track and collection metadata… | $0.045 per run in this example (actual price may vary) |
| [`netease-music/similar-playlists`](../models/netease-music/similar-playlists.md) | List public playlists recommended by NetEase Cloud Music for a target song ID or URL. Returns playlist metadata such as title, curator… | $0.045 per run in this example (actual price may vary) |
| [`netease-music/similar-songs`](../models/netease-music/similar-songs.md) | List recommended similar tracks for a given NetEase Cloud Music song ID or song URL. Returns track metadata including title, artist names,… | $0.045 per run in this example (actual price may vary) |
| [`netease-music/song-detail`](../models/netease-music/song-detail.md) | Get track metadata, album information, popularity metrics, and timestamped lyrics for a NetEase Cloud Music song ID or URL. | $0.025001 per run in this example (actual price may vary) |
| [`netease-music/song-facts`](../models/netease-music/song-facts.md) | Retrieve encyclopedia metadata, genre classifications, mood tags, and favorite counts for a track using its NetEase Cloud Music song ID or… | $0.025001 per run in this example (actual price may vary) |
| [`netease-music/top-artists`](../models/netease-music/top-artists.md) | List the top 100 popular artists on NetEase Cloud Music along with their ranking, song counts, and album counts. Accepts an optional… | $0.045 per run in this example (actual price may vary) |
| [`netease-music/top-playlists`](../models/netease-music/top-playlists.md) | List top-ranked and trending playlists on NetEase Cloud Music across all categories or filtered by a specific music genre. | $0.045 per run in this example (actual price may vary) |
| [`netease-music/toplist`](../models/netease-music/toplist.md) | Retrieve current music chart rankings, track metadata, and playlist performance metrics from NetEase Cloud Music using optional pagination… | $0.001–$0.005 per run in these examples (actual price may fall outside this range) |
| [`netease-music/toplist-catalog`](../models/netease-music/toplist-catalog.md) | List official charts from NetEase Cloud Music, including play counts, subscriber counts, and preview tracks, filtered optionally by… | $0.045 per run in this example (actual price may vary) |
| [`netease-music/trending-searches`](../models/netease-music/trending-searches.md) | List current trending search queries on NetEase Cloud Music with their ranks and popularity heat scores. Accepts an optional limit… | $0.0045 per run in this example (actual price may vary) |

## Quick start

[Preview `netease-music/album-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=netease-music%2Falbum-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/album-detail", "album_id": "18905"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
