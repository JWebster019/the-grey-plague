# Voice-over script and music prompt

The showcase has a narrator voice made in **ElevenLabs**, music made in **Suno**, and real gameplay footage. Both audio files are AI-generated, and the credits say so. The timings match the [storyboard](../storyboard.md).

## Voice-over (ElevenLabs)

**Voice:** in the Voice Library, search for "storyteller", "narrator" or "deep fantasy". Pick a warm, low, older voice with a slight rasp, not a hype-trailer voice. For Lumina's one line, use a second, younger and brighter voice.

**Model:** Eleven v3 understands the square-bracket tags below. On Multilingual v2, delete the tags; the "..." pauses still work.

**Settings to start from:**
- Stability: about 45%. Lower is more dramatic but can wobble.
- Similarity: 75%.
- Style exaggeration: 20 to 30%.
- Speed: 0.95.

**Generate each line as its own clip** and save it with the file name shown. That lets the edit place every line on its scene and leave room for the music. Re-roll any line until it sounds right.

About 115 words in total, roughly 50 seconds of speech inside a 60-second video.

| File | Scene | Time | Voice | Line |
|---|---|---|---|---|
| `vo-1a.mp3` | 1 · Problem | 0–6 s | Narrator | [softly] Brindle was a quiet farming village... until the grey plague came. |
| `vo-1b.mp3` | 1 · Problem | 6–12 s | Narrator | [ominous] Now the sick don't stay in their beds. [pause] They rise. |
| `vo-2.mp3` | 2 · Pick a class | 12–24 s | Narrator | Choose your path. Eight classes, from Fighter to Mage, each with its own skills and spells to master. |
| `vo-3.mp3` | 3 · Pick a side | 24–36 s | Narrator | Then choose a side. The Purifiers would burn the plague out. The Merciful would heal the sick. Both swear they can save the kingdom. |
| `vo-4a.mp3` | 4 · The world reacts | 36–44 s | Narrator | Every character remembers what you've done. And when you lose your way... |
| `vo-4b.mp3` | 4 · The world reacts | 44–48 s | Lumina | [cheerful] Lost? Just ask me! |
| `vo-5.mp3` | 5 · Result | 48–60 s | Narrator | [building] Follow the trail, all the way to the top... [pause] and find out who is really behind the plague. [beat] The Grey Plague. Your story starts in Brindle. |

The narrator never reads the join address. It's on the end card, where people can pause and copy it.

**Spoiler rule:** the script never names who is behind the plague.

## Music (Suno)

Use **Custom** mode with **Instrumental** turned on. Make several takes and keep the one whose big hit lands about two thirds of the way in. Suno songs run two minutes or more, so the edit cuts a 60-second stretch and fades it out under the end card.

**Style prompt (main option, dark and epic):**

```
Instrumental cinematic dark fantasy trailer with medieval folk colour. Opens on a lonely music box and low cello drone with an eerie wordless choir pad. Builds with frame drums and taiko, a string ostinato, and a fiddle and tin whistle melody. Swells to a huge brass and choir hit, then a sudden stop into a soft, hopeful piano outro. Minor key, slow build, about 90 BPM, no vocals.
```

**Style prompt (lighter option, adventurous):**

```
Instrumental fantasy adventure theme, warm and hopeful with a hint of danger. Plucked lute and soft piano intro, gentle strings, then a rising folk melody on fiddle and flute over light hand drums, building to a full orchestral swell with horns, ending on a calm, glowing piano chord. Major key with minor turns, about 100 BPM, no vocals.
```

**Exclude styles** (if your Suno version has the field): `vocals, lyrics, EDM, dubstep, trap, autotune, rock guitar`

Suno blocks artist names in prompts, so describe the sound instead, as above.

## Recorded lines (Dec 1)

The seven lines are in [`audio/`](audio/). Total speech is 42.5 seconds, and every line fits its scene slot.

| File | Length | Slot |
|---|---|---|
| vo-1a | 4.6 s | 6 s |
| vo-1b | 4.9 s | 6 s |
| vo-2 | 7.1 s | 12 s |
| vo-3 | 9.2 s | 12 s |
| vo-4a | 4.2 s | 8 s |
| vo-4b | 2.1 s | 4 s |
| vo-5 | 10.4 s | 12 s |

The two scene 1 lines are about 9 dB quieter than the rest (the soft and ominous reads), so the edit levels every line to the same loudness.

## Music track and the cut (Dec 1)

The track is **"The Last Music Box"** (Suno, Jack's paid plan), [`audio/the-last-music-box.mp3`](audio/the-last-music-box.mp3). It's 90 seconds at about 92 BPM, and it has this shape:

| Time in track | What happens |
|---|---|
| 0:00–0:07 | Quiet music-box intro |
| 0:07 | Drums come in |
| 0:16–1:12 | Full build |
| 1:12–1:20 | Sudden drop: the low end falls away |
| 1:19.9 | The big hit, with everything back in |
| 1:29 | End |

To fit 64 seconds, the edit keeps 0:00–0:23 of the track. It then jumps exactly 10 bars ahead, to 0:48.7, with a 0.3 s crossfade on the beat, and plays to the end. I chose the jump point by comparing how alike the music sounds on each side of every bar-aligned cut.

This lines up three moments in the video:
- **0:07:** the drums enter as "Now the sick don't stay in their beds" begins.
- **About 0:47 to 0:54:** the drop sits under "Follow the trail, all the way to the top... and find out who is really behind the plague".
- **0:54.3:** the hit lands on "The Grey Plague". Then the music plays out under the end card.

The exact times are in [`timeline.json`](timeline.json), which the Remotion edit reads. [`audio/scratch-mix.mp3`](audio/scratch-mix.mp3) is a voice-plus-music test mix on that timeline, made by [`make-scratch-mix.py`](make-scratch-mix.py). In it:
- Every voice line is levelled to the same loudness.
- The music ducks under the voice by about 8 to 12 dB.
- The whole mix sits at about -16 LUFS.

## Mixing the two

- Keep the voice on top and lower the music by about 10 to 12 dB under each line. Bring it back up in the gaps.
- Line up the music's big hit with the Scene 5 line "and find out who is really behind the plague".
- Voice lines were made on Jack's paid ElevenLabs plan, so no ElevenLabs credit is required. The class rules still ask us to label AI-generated material, so the end credits list "Voice: ElevenLabs (AI)" and "Music: Suno (AI)".
- Export the files as MP3 or WAV and keep the names above.
