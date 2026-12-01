# Showcase storyboard (target: 60 seconds)

**Audience:** a Minecraft player deciding whether to join. **Story:** the problem, how you play, the result. Captions on screen the whole way, so it works muted. Narration by an ElevenLabs voice and music from Suno, both labelled as AI-generated in the credits. The script, file names and music prompts are in [the voice-over and music notes](source/voiceover-and-music.md).

| # | Scene | Time | On screen | Caption | Footage to record |
|---|---|---|---|---|---|
| 1 | **Problem**: the plague | 0–12 s | Slow pan over Brindle at dusk, then zombies at the walls | "Minecraft adventure maps are short. We wanted a whole story." → "A plague is turning villagers into the walking dead." | `p1-brindle-dusk-pan` (F1, HUD off), `p2-night-attack` |
| 2 | **Workflow**: pick a class | 12–24 s | K menu, pick a class, then a spell cast | "Pick one of 8 classes." | `w1-class-picker`, `w2-spell-cast` (HUD on) |
| 3 | **Workflow**: pick a side | 24–36 s | The two camps side by side; Odo chained at dawn | "Join the Purifiers or the Merciful." | `w3-camps-wide` (F1), `w4-odo-dawn` |
| 4 | **Workflow**: the world reacts | 36–48 s | NPC dialogue that mentions your choice; Lumina answering; waystone jump | "Characters remember your choices. Ask Lumina when you're lost." | `w5-npc-dialogue`, `w6-lumina-question`, `w7-waystone-travel` |
| 5 | **Result** | 48–60 s | Vane Manor from a distance, then the estate deed; end card with the join address | "Find out who is behind the plague." → "The Grey Plague · Minecraft Java 1.21.1 · join: chords-myself.tun.ply.gg" | `r1-manor-approach` (F1), `r2-estate-deed` |

**Motion ideas:** an animated title card, a quick zoom into the class picker, the infographic's story path drawn in as a transition between scenes 2 and 4, and a captioned end card.

**Tool plan:** edit in Remotion (React video), which gives captions, transitions and the diagram reveal in code. Voice lines and music are placed on each scene's start time, with the music lowered under the voice. Source goes in `source/`. The ChatGPT trailer from Nov 30 stays a separate documentary asset; this video is a new cut.

**Recording checklist (tonight):** 1080p, 30 or 60 fps, MP4. Make each clip 10–60 s with 2 s of stillness at both ends, named as in the "Footage to record" column.
