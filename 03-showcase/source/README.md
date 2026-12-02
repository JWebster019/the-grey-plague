# Showcase source

How the 64-second trailer (`../showcase.mp4`) was made, and how to rebuild it.

| File | What it is |
|---|---|
| [voiceover-and-music.md](voiceover-and-music.md) | The ElevenLabs script, Suno prompts, and how the music was cut to fit |
| `audio/` | The seven voice lines, the Suno track, and `scratch-mix.mp3` (the finished soundtrack) |
| [timeline.json](timeline.json) | Audio timeline: where each voice line and the music cut sit |
| [make-scratch-mix.py](make-scratch-mix.py) | Builds `audio/scratch-mix.mp3` from timeline.json |
| [edit.json](edit.json) | Picture edit: every shot (which clip, in-point, crop), the on-screen labels and the captions |
| [make-shots.py](make-shots.py) | Cuts each shot from Jack's raw OBS clips into `remotion/public/clips/` |
| `remotion/` | The Remotion project that lays out shots, captions, labels, the title card and the end card, and renders the MP4 |

## Footage

Jack recorded the clips in OBS on Dec 1, 2026, at 1280x720 and 30 fps on the live server. The raw `.mkv` clips aren't in the repo because of their size. Shots are cropped past the HUD where it would distract, and menus and dialogue are shown full frame. Two planned clips weren't recorded, the waystone jump and the estate deed, so scene 4 ends on Lumina and scene 5 uses the town approach.

## Rebuild

```
python3 make-scratch-mix.py                  # only if the audio timeline changed
cp audio/scratch-mix.mp3 remotion/public/audio/mix.mp3
python3 make-shots.py /path/to/raw/clips     # writes remotion/public/clips/shotNN.mp4
cd remotion && npm install
npm run studio                               # preview and adjust in the browser
npm run render                               # writes remotion/out/showcase.mp4
```

The site's copy is re-encoded for size: `ffmpeg -i remotion/out/showcase.mp4 -c:v libx264 -preset slow -crf 22 -c:a copy -movflags +faststart ../showcase.mp4`.

**Credits shown on the end card:** built by Jack and Lauren. Voice by ElevenLabs (AI), music by Suno (AI), both on paid plans. All footage is real gameplay. Fonts are Pixelify Sans and Jersey 15 (SIL Open Font License).
