# Mureka models on SandBase · Pricing and examples

Choose a category, then open an ID for pricing, inputs and code examples.

- [Audio models (26)](#audio-models)
- [Video models (1)](#video-models)
- [Quick start](#quick-start)

[Search Mureka in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Mureka%22) · Add keywords or filter by type and price. No API key required.

## Audio models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`mureka/8/instrumental`](../models/mureka/8/instrumental.md) | Mureka 8 Instrumental generates instrumental music without vocals from a text description or from an uploaded instrumental reference. | [$0.045 per run](https://sandbaseai.github.io/cli/?model=mureka%2F8%2Finstrumental#inspect) |
| [`mureka/8/song`](../models/mureka/8/song.md) | Mureka 8 Song generates a complete song with vocals from your lyrics or from a text description, with genre, vocal gender, reference… | [$0.3 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=mureka%2F8%2Fsong#inspect) |
| [`mureka/8/song/extend`](../models/mureka/8/song/extend.md) | Mureka 8 Song Extend lengthens a Mureka song or uploaded audio from a chosen timestamp with new lyrics, adding to the end or the beginning. | [$0.1 per run](https://sandbaseai.github.io/cli/?model=mureka%2F8%2Fsong%2Fextend#inspect) |
| [`mureka/8/song/remix`](../models/mureka/8/song/remix.md) | Mureka 8 Song Remix re-arranges a Mureka song or uploaded full song into a new style using complete lyrics and a prompt for genre, mood,… | [$0.2 per run](https://sandbaseai.github.io/cli/?model=mureka%2F8%2Fsong%2Fremix#inspect) |
| [`mureka/8/soundtrack`](../models/mureka/8/soundtrack.md) | Mureka 8 Soundtrack composes a soundtrack that fits an uploaded video or image, with optional style guidance and audio range control. | [$0.1 per run](https://sandbaseai.github.io/cli/?model=mureka%2F8%2Fsoundtrack#inspect) |
| [`mureka/8/track`](../models/mureka/8/track.md) | Mureka 8 Track generates a new vocal or instrument track, such as drums, bass or strings, for an existing Mureka song or uploaded audio. | [$0.09 per run](https://sandbaseai.github.io/cli/?model=mureka%2F8%2Ftrack#inspect) |
| [`mureka/9.5/instrumental`](../models/mureka/9.5/instrumental.md) | Mureka 9.5 Instrumental generates instrumental music without vocals from a text description or from an uploaded instrumental reference. | [$0.15 per run](https://sandbaseai.github.io/cli/?model=mureka%2F9.5%2Finstrumental#inspect) |
| [`mureka/9.5/song`](../models/mureka/9.5/song.md) | Mureka 9.5 Song generates a complete song with vocals from your lyrics or from a text description, with genre, vocal gender, reference… | [$0.5 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=mureka%2F9.5%2Fsong#inspect) |
| [`mureka/9.5/song/remix`](../models/mureka/9.5/song/remix.md) | Mureka 9.5 Song Remix re-arranges a Mureka song or uploaded audio into a new style using complete lyrics and a prompt for genre, mood,… | [$0.5 per run](https://sandbaseai.github.io/cli/?model=mureka%2F9.5%2Fsong%2Fremix#inspect) |
| [`mureka/9.5/soundtrack`](../models/mureka/9.5/soundtrack.md) | Mureka 9.5 Soundtrack composes a soundtrack that fits an uploaded video or image, with optional style guidance and audio range control. | [$0.1 per run](https://sandbaseai.github.io/cli/?model=mureka%2F9.5%2Fsoundtrack#inspect) |
| [`mureka/9.6/instrumental`](../models/mureka/9.6/instrumental.md) | Mureka 9.6 Instrumental generates instrumental music without vocals from a text description or from an uploaded instrumental reference. | [$0.15 per run](https://sandbaseai.github.io/cli/?model=mureka%2F9.6%2Finstrumental#inspect) |
| [`mureka/9.6/song`](../models/mureka/9.6/song.md) | Mureka 9.6 Song generates a complete song with vocals from your lyrics or from a text description, with genre, vocal gender, reference… | [$0.5 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=mureka%2F9.6%2Fsong#inspect) |
| [`mureka/9/instrumental`](../models/mureka/9/instrumental.md) | Mureka 9 Instrumental generates instrumental music without vocals from a text description or from an uploaded instrumental reference. | [$0.045 per run](https://sandbaseai.github.io/cli/?model=mureka%2F9%2Finstrumental#inspect) |
| [`mureka/9/song`](../models/mureka/9/song.md) | Mureka 9 Song generates a complete song with vocals from your lyrics or from a text description, with genre, vocal gender, reference… | [$0.3 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=mureka%2F9%2Fsong#inspect) |
| [`mureka/9/soundtrack`](../models/mureka/9/soundtrack.md) | Mureka 9 Soundtrack composes a soundtrack that fits an uploaded video or image, with optional style guidance and audio range control. | [$0.1 per run](https://sandbaseai.github.io/cli/?model=mureka%2F9%2Fsoundtrack#inspect) |
| [`mureka/files/upload`](../models/mureka/files/upload.md) | Mureka File Upload stores an audio, image or video file with Mureka and returns a reusable ID for other Mureka models, such as reference,… | [$0.01 per run](https://sandbaseai.github.io/cli/?model=mureka%2Ffiles%2Fupload#inspect) |
| [`mureka/lyrics`](../models/mureka/lyrics.md) | Mureka Lyrics Generation writes a song title and complete structured lyrics from a topic, theme or title. | [$0.009 per run](https://sandbaseai.github.io/cli/?model=mureka%2Flyrics#inspect) |
| [`mureka/lyrics/extend`](../models/mureka/lyrics/extend.md) | Mureka Lyrics Extension continues existing song lyrics while keeping their theme, structure and section labels. | [$0.002 per run](https://sandbaseai.github.io/cli/?model=mureka%2Flyrics%2Fextend#inspect) |
| [`mureka/podcast`](../models/mureka/podcast.md) | Mureka Podcast generates multi-speaker podcast audio from up to 10 ordered conversation turns, each with its own text and built-in voice. | [variable (reference: $0.115)](https://sandbaseai.github.io/cli/?model=mureka%2Fpodcast#inspect) |
| [`mureka/song/describe`](../models/mureka/song/describe.md) | Mureka Song Description analyzes a song and returns a written description with its instruments, genres and descriptive tags. | [$0.1 per run](https://sandbaseai.github.io/cli/?model=mureka%2Fsong%2Fdescribe#inspect) |
| [`mureka/song/edit`](../models/mureka/song/edit.md) | Mureka Song Edit rewrites a selected time region of a Mureka song or uploaded audio with replacement lyrics. | [$0.1 per run](https://sandbaseai.github.io/cli/?model=mureka%2Fsong%2Fedit#inspect) |
| [`mureka/song/recognize`](../models/mureka/song/recognize.md) | Mureka Lyrics Recognition analyzes an uploaded song and returns its duration and the recognized lyrics with timing. | [$0.01 per run](https://sandbaseai.github.io/cli/?model=mureka%2Fsong%2Frecognize#inspect) |
| [`mureka/song/stem`](../models/mureka/song/stem.md) | Mureka Stem Separation splits a song into separate vocal and instrument stems and returns them as a ZIP archive, with MIDI stems on… | [$0.06–$0.7 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=mureka%2Fsong%2Fstem#inspect) |
| [`mureka/song/transcribe`](../models/mureka/song/transcribe.md) | Mureka Music Transcription converts a Mureka song or uploaded music into a ZIP archive that can include MusicXML, PDF sheet music and… | [$0.2 per run](https://sandbaseai.github.io/cli/?model=mureka%2Fsong%2Ftranscribe#inspect) |
| [`mureka/speech`](../models/mureka/speech.md) | Mureka Speech converts up to 500 characters of text into spoken audio with a built-in voice preset or a custom uploaded voice. | [variable (reference: $0.04085)](https://sandbaseai.github.io/cli/?model=mureka%2Fspeech#inspect) |
| [`mureka/voice/clone`](../models/mureka/voice/clone.md) | Mureka Voice Clone creates a reusable singing voice from a 15–30 second vocal recording and returns a vocal ID for Mureka song generation. | [$3.5 per run](https://sandbaseai.github.io/cli/?model=mureka%2Fvoice%2Fclone#inspect) |

## Video models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`mureka/lyrics-video`](../models/mureka/lyrics-video.md) | Mureka Lyrics Video turns a Mureka song or uploaded audio into a lyrics video with selectable layout, aspect ratio, title, background and… | [$0.1 per run](https://sandbaseai.github.io/cli/?model=mureka%2Flyrics-video#inspect) |

## Quick start

[Preview `mureka/8/instrumental` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=mureka%2F8%2Finstrumental) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/8/instrumental", "prompt": "Calm lo-fi beat with warm piano and soft vinyl crackle"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
