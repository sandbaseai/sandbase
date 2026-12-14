# Discogs API: 7 endpoints with pricing and code examples

Call 7 Discogs endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`discogs/artist`](../models/discogs/artist.md) | One Discogs artist or group by artist ID: name, real name, profile text, name variations, aliases, members (for groups) or groups (for… | about $0.01 per call |
| [`discogs/artist-releases`](../models/discogs/artist-releases.md) | Releases by an artist (their discography as Discogs credits it), one page at a time: masters and standalone releases as discogs.com groups… | about $0.01 per call |
| [`discogs/label`](../models/discogs/label.md) | One Discogs label by label ID: name, profile, contact info, parent label, sublabels, external URLs and images. | about $0.01 per call |
| [`discogs/label-releases`](../models/discogs/label-releases.md) | A label's catalog, one page at a time: one row per catalog number, shown by its first release, with artist, title, format and year, in… | about $0.01 per call |
| [`discogs/master`](../models/discogs/master.md) | One Discogs master release (the grouping of all pressings of the same album or single) by master ID: title, artists, original year, main… | about $0.01 per call |
| [`discogs/release`](../models/discogs/release.md) | One Discogs release (a specific pressing or edition) by release ID: artists, labels with catalog numbers, companies and pressing plants,… | about $0.01 per call |
| [`discogs/search`](../models/discogs/search.md) | Search the Discogs database for releases, masters, artists or labels by free text, artist, release title, track, label, catalog number or… | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "discogs/artist", "artist_id": 3840}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
