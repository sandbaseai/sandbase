# Mureka models API: 25 endpoints with pricing and code examples

Call 25 Mureka models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`mureka/8/instrumental`](../models/mureka/8/instrumental.md) | Mureka 8 Instrumental generates instrumental music without vocals from a text description or from an uploaded instrumental reference. | from $0.07 per run, depending on parameters |
| [`mureka/8/song`](../models/mureka/8/song.md) | Mureka 8 Song generates a complete song with vocals from your lyrics or from a text description, with genre, vocal gender, reference… | from $0.3 per run, depending on parameters |
| [`mureka/8/song/extend`](../models/mureka/8/song/extend.md) | Mureka 8 Song Extend lengthens a Mureka song or uploaded audio from a chosen timestamp with new lyrics, adding to the end or the beginning. | from $0.15 per run, depending on parameters |
| [`mureka/8/song/remix`](../models/mureka/8/song/remix.md) | Mureka 8 Song Remix re-arranges a Mureka song or uploaded full song into a new style using complete lyrics and a prompt for genre, mood,… | from $0.2 per run, depending on parameters |
| [`mureka/8/soundtrack`](../models/mureka/8/soundtrack.md) | Mureka 8 Soundtrack composes a soundtrack that fits an uploaded video or image, with optional style guidance and audio range control. | from $0.1 per run, depending on parameters |
| [`mureka/8/track`](../models/mureka/8/track.md) | Mureka 8 Track generates a new vocal or instrument track, such as drums, bass or strings, for an existing Mureka song or uploaded audio. | from $0.09 per run, depending on parameters |
| [`mureka/9.5/instrumental`](../models/mureka/9.5/instrumental.md) | Mureka 9.5 Instrumental generates instrumental music without vocals from a text description or from an uploaded instrumental reference. | from $0.225 per run, depending on parameters |
| [`mureka/9.5/song`](../models/mureka/9.5/song.md) | Mureka 9.5 Song generates a complete song with vocals from your lyrics or from a text description, with genre, vocal gender, reference… | from $0.75 per run, depending on parameters |
| [`mureka/9.5/song/remix`](../models/mureka/9.5/song/remix.md) | Mureka 9.5 Song Remix re-arranges a Mureka song or uploaded audio into a new style using complete lyrics and a prompt for genre, mood,… | from $0.5 per run, depending on parameters |
| [`mureka/9.5/soundtrack`](../models/mureka/9.5/soundtrack.md) | Mureka 9.5 Soundtrack composes a soundtrack that fits an uploaded video or image, with optional style guidance and audio range control. | from $0.1 per run, depending on parameters |
| [`mureka/9/instrumental`](../models/mureka/9/instrumental.md) | Mureka 9 Instrumental generates instrumental music without vocals from a text description or from an uploaded instrumental reference. | from $0.07 per run, depending on parameters |
| [`mureka/9/song`](../models/mureka/9/song.md) | Mureka 9 Song generates a complete song with vocals from your lyrics or from a text description, with genre, vocal gender, reference… | from $0.3 per run, depending on parameters |
| [`mureka/9/soundtrack`](../models/mureka/9/soundtrack.md) | Mureka 9 Soundtrack composes a soundtrack that fits an uploaded video or image, with optional style guidance and audio range control. | from $0.1 per run, depending on parameters |
| [`mureka/files/upload`](../models/mureka/files/upload.md) | Mureka File Upload stores an audio, image or video file with Mureka and returns a reusable ID for other Mureka models, such as reference,… | from $0.01 per run, depending on parameters |
| [`mureka/lyrics`](../models/mureka/lyrics.md) | Mureka Lyrics Generation writes a song title and complete structured lyrics from a topic, theme or title. | from $0.015 per run, depending on parameters |
| [`mureka/lyrics-video`](../models/mureka/lyrics-video.md) | Mureka Lyrics Video turns a Mureka song or uploaded audio into a lyrics video with selectable layout, aspect ratio, title, background and… | from $0.1 per run, depending on parameters |
| [`mureka/lyrics/extend`](../models/mureka/lyrics/extend.md) | Mureka Lyrics Extension continues existing song lyrics while keeping their theme, structure and section labels. | from $0.003 per run, depending on parameters |
| [`mureka/podcast`](../models/mureka/podcast.md) | Mureka Podcast generates multi-speaker podcast audio from up to 10 ordered conversation turns, each with its own text and built-in voice. | about $0.115 per call |
| [`mureka/song/describe`](../models/mureka/song/describe.md) | Mureka Song Description analyzes a song and returns a written description with its instruments, genres and descriptive tags. | from $0.15 per run, depending on parameters |
| [`mureka/song/edit`](../models/mureka/song/edit.md) | Mureka Song Edit rewrites a selected time region of a Mureka song or uploaded audio with replacement lyrics. | from $0.1 per run, depending on parameters |
| [`mureka/song/recognize`](../models/mureka/song/recognize.md) | Mureka Lyrics Recognition analyzes an uploaded song and returns its duration and the recognized lyrics with timing. | from $0.015 per run, depending on parameters |
| [`mureka/song/stem`](../models/mureka/song/stem.md) | Mureka Stem Separation splits a song into separate vocal and instrument stems and returns them as a ZIP archive, with MIDI stems on… | from $0.09 to $1.05 per run, depending on parameters |
| [`mureka/song/transcribe`](../models/mureka/song/transcribe.md) | Mureka Music Transcription converts a Mureka song or uploaded music into a ZIP archive that can include MusicXML, PDF sheet music and… | from $0.2 per run, depending on parameters |
| [`mureka/speech`](../models/mureka/speech.md) | Mureka Speech converts up to 500 characters of text into spoken audio with a built-in voice preset or a custom uploaded voice. | about $0.04085 per call |
| [`mureka/voice/clone`](../models/mureka/voice/clone.md) | Mureka Voice Clone creates a reusable singing voice from a 15–30 second vocal recording and returns a vocal ID for Mureka song generation. | from $7.5 per run, depending on parameters |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/8/instrumental", "prompt": "Calm lo-fi beat with warm piano and soft vinyl crackle"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
