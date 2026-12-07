# Multimodal Storytelling Reflection

## 1. Cross-Modal Alignment and Non-Speech Cues

Scene 1 pairs a quiet twilight skyline with a brief description of a silent city. The visible setting supports the narration's calm mood. Scene 2 places a large eye below colorful sky effects, matching the main subjects. Its stylized surface gives limited support for the robotic material requested in the image prompt.

Scene 3 shows a warm library and an open book resting on a surface. The narration says, "The book floated gently." This is **modality mismatch**: the subject and setting agree, and the central action does not. The image prompt explicitly requests a hovering book, so the missing spatial relationship appears in the generated illustration.

| Scene | Requested cues | Listening result | Audio duration | Generation time |
|---|---|---|---:|---:|
| 1 | `[sighs]` | Sigh audible | 4.44 s | 29.33 s |
| 2 | `[gasps]` | Gasp audible | 7.53 s | 51.63 s |
| 3 | `[laughs] [music]` | Laughter audible; music absent | 13.75 s | 89.23 s |

Listening confirmed the sigh, gasp, and laughter cues. No music was audible in scene 3. This is a **silent failure** in non-speech control: Bark produced a waveform without the requested music.

The first two clips meet the 2–8-second requirement. Scene 3 exceeds the upper limit by 5.75 seconds. All clips retain their full generated waveforms. Short text alone did not constrain the third clip's duration.

## 2. Audio–Visual Synchronization

The current application displays static images beside independent audio players. For a proposed video, waveform duration would control each image's display interval: `len(Audio) / SampleRate`. A 30-fps timeline would hold the image for that duration, trim the final frame interval, and start the next scene when the narration ends.

```text
Fps = 30
StartTime = 0
for Scene in Scenes:
    Audio, SampleRate = LoadAudio(Scene["AudioPath"])
    Duration = len(Audio) / SampleRate
    FrameCount = Ceil(Duration * Fps)
    AddImageFrames(Scene["ImagePath"], FrameCount, Fps, StartTime, Duration)
    AddAudio(Audio, SampleRate, StartTime)
    StartTime = StartTime + Duration
```

## 3. Prompt Design and Alignment

The third prompt describes a book hovering in mid-air, and SDXL places it on a surface. A proposed revision makes the spatial constraint explicit: "An open book suspended above a library table, with a clear air gap beneath it and a separate shadow on the tabletop; side view, warm golden light, digital painting." The visible gap and shadow provide concrete cues for the floating action.

A pipeline improvement would generate the illustration first, inspect its visible content, and verify a caption before speech synthesis. That caption could guide a narration revision, followed by Bark generation. Human review would check the key action and setting at this step.

## 4. Production Cost

At the specified ElevenLabs rate of $0.30 per 1,000 characters, the two scenarios give:

| Scenario | Character count | API fee |
|---|---:|---:|
| Audiobook | 80,000 | $24 |
| 500 lessons, 150 words each | 500 × 150 × 6 = 450,000 | $135 |

The lesson estimate assumes six characters per word, including spaces. Bark has no per-character API fee, giving API-fee differences of $24 and $135.

A production decision also depends on speech naturalness, pronunciation, generation latency, service reliability, and voice consistency across scenes or lessons. These factors affect listening quality, delivery speed, and the amount of manual correction required.
