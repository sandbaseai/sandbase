# Spotify API: 12 endpoints with pricing and code examples

Call 12 Spotify endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`spotify/album`](../models/spotify/album.md) | Fetch a Spotify album's tracklist, play counts, label, and release details by album URL or ID. | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=spotify%2Falbum#inspect) |
| [`spotify/artist`](../models/spotify/artist.md) | Fetch a Spotify artist's discography (albums, singles, top tracks) and metadata by artist URL or ID. | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=spotify%2Fartist#inspect) |
| [`spotify/episode`](../models/spotify/episode.md) | Get metadata and media details for a specific Spotify podcast episode using its URL, URI, or episode ID. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=spotify%2Fepisode#inspect) |
| [`spotify/lyrics`](../models/spotify/lyrics.md) | Get plain text lyrics and synchronized line timestamps for a track using its Spotify URL, URI, or ID. | [$0.001791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=spotify%2Flyrics#inspect) |
| [`spotify/play-count`](../models/spotify/play-count.md) | Fetch stream counts and stats for a Spotify track, album, or artist URL. | [variable (reference: $0.0022)](https://sandbaseai.github.io/cli/?model=spotify%2Fplay-count#inspect) |
| [`spotify/playlist`](../models/spotify/playlist.md) | Retrieve metadata and track listings for a Spotify playlist using its URL, URI, or identifier. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=spotify%2Fplaylist#inspect) |
| [`spotify/podcast`](../models/spotify/podcast.md) | Fetch a Spotify podcast show's name, publisher, description, rating, and topics by show URL or ID. | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=spotify%2Fpodcast#inspect) |
| [`spotify/podcast-episodes`](../models/spotify/podcast-episodes.md) | List a Spotify podcast show's episodes with titles, durations, descriptions, and release dates by show URL or ID. | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=spotify%2Fpodcast-episodes#inspect) |
| [`spotify/profile`](../models/spotify/profile.md) | Look up metadata and track listings for Spotify entities using an open.spotify.com URL, Spotify URI, or raw entity ID. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=spotify%2Fprofile#inspect) |
| [`spotify/search`](../models/spotify/search.md) | Search Spotify for matching tracks, albums, artists, podcasts, and playlists by keyword. | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=spotify%2Fsearch#inspect) |
| [`spotify/track`](../models/spotify/track.md) | Fetch a Spotify track's play count, popularity, duration, and album details by track URL or ID. | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=spotify%2Ftrack#inspect) |
| [`spotify/user`](../models/spotify/user.md) | Get public profile information, verification status, and public playlists for a Spotify user account using their username or profile URL. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=spotify%2Fuser#inspect) |

## Quick start

[Preview `spotify/album` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=spotify%2Falbum) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "spotify/album", "url": "https://open.spotify.com/album/0pgrg7phBbnwGJ2HBEl9EG"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
