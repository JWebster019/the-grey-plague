# Tool log

Everyone and everything that built The Grey Plague, what each was used for, and what we had to correct. The handout asks for at least three tools investigated and at least two used successfully. Below, Claude, Ollama/Qwen3, ElevenLabs, Suno and Remotion were used; Llama 3.2 and Qwen3 (thinking build) were investigated and rejected.

## Builders

| Who | Role |
|---|---|
| **Jack** | Game systems, server, mods, testing, final decisions. Directed every AI session and approved each change before it went on the server. |
| **Lauren** | Story and dialogue: the Nov 11 story handoff (41 story decisions and every character's lines), world and sign translation work, playtesting. |

## AI tools

| Tool and source | Version | Installed / enabled | Task and output evidence | Human correction | Usefulness |
|---|---|---|---|---|---|
| **Claude** (Anthropic), in Claude Code project threads with the game repo and the laptop server connected | Claude Code, web and desktop app | Project linked to the GitHub repo, Jack's desktop client folder and the laptop's server folder | Wrote and debugged the datapack, quests, NPC dialogue generator, and three custom mods (rpg_guide, rpg_travel, rpg_keys), plus this handoff. Evidence: 123 commits and PRs #1–#16 in the private RPG-Minecraft repo, and [the changelog](04-prove/changelog.md). | Mostly iteration rather than rewrites. Quest exceptions were reworked so tasks complete automatically instead of needing checkmarks to click. Lumina's journal screen took several rounds to become intuitive. | High. Built almost all of the game logic. |
| **Ollama + Qwen3 4B Instruct** (Lumina's brain) | Ollama 0.40.15, model `qwen3:4b-instruct` | Installed with winget on the server laptop (RTX 3050, 4 GB) and called by our rpg_guide mod | Answers player questions in Lumina's journal (G). Measured about 1.5 s warm, 8 s cold, 38 tokens/s. | It guessed keybinds even when told not to, so code now drops guessed keys. Its answers ran long and used emoji, so they're limited in the prompt. | Medium-high. Works offline and free, but a small model can be wrong. |
| **ElevenLabs** (AI voice) | Eleven v3 voices, Jack's paid plan | Web app | The trailer's narration: seven lines in [03-showcase/source/audio](03-showcase/source/audio/), written from [the script](03-showcase/source/voiceover-and-music.md). | Jack picked the voices and re-rolled lines until they sounded right. The two opening lines came out about 9 dB quieter, so they were levelled in the mix. | High. Natural narration without recording ourselves. |
| **Suno** (AI music) | Jack's paid plan | Web app | The trailer's music, "The Last Music Box", from the prompt in [the voice-over and music notes](03-showcase/source/voiceover-and-music.md). | The 90-second track was cut by 10 bars on the beat to fit, and its abrupt ending was replaced with a 5-second fade at Jack's request. | High. One take gave a usable build, drop and hit. |
| **Remotion** (video in code) | 4.0.548 | npm, in the Claude Code workspace | Claude laid out the trailer (shots, captions, labels, title and end cards) from [edit.json](03-showcase/source/edit.json) and rendered [showcase.mp4](03-showcase/showcase.mp4). | Shots that caught the pause menu were re-cut, and the HUD crop was adjusted where tooltips showed. | High. Every cut and caption is in the source, so the video can be rebuilt. |
| **Llama 3.2 3B** (investigated) | `llama3.2:3b` via Ollama | Pulled and tested on the laptop | Compared against Qwen3 for Lumina. | Faster, but it invented places and names, so it was rejected and kept only as a backup. | Low for this job. |
| **Qwen3 4B, thinking build** (investigated) | `qwen3:4b` via Ollama | Pulled and tested | Compared for Lumina. | It ignored the setting that turns off its "thinking" output, so it was too slow and verbose. Rejected. | Not usable here. |

## Game platform

| Piece | Version | Why we chose it |
|---|---|---|
| **Minecraft: Java Edition** | **1.21.1**, pinned | Mods only exist for Java Edition. 1.21.1 is a version every mod we needed supports: FTB Quests, Easy NPC, Iron's Spells, Pufferfish's Skills, Waystones and Lightman's Currency. Pinning it means every player and the server run exactly the same game. |
| **NeoForge** | **21.1.259** | The mod loader, which is what lets Minecraft run mods at all. We needed NeoForge because our core mods (FTB Quests, Easy NPC, Iron's Spells, Pufferfish's Skills) all have NeoForge 1.21.1 builds. It's the actively maintained successor to Forge, and our own three mods are built against it. We checked every mod for a NeoForge 1.21.1 build before adding it. One we wanted, the RPG Class Selection picker, was Fabric-only, so we built classes with Pufferfish's Skills instead. *(Jack: add anything else that drove the choice.)* |

## Supporting tools

| Tool | Used for |
|---|---|
| CurseForge app | Building and sharing the modpack profile |
| GitHub | Code, history, pull requests, and hosting the custom .jar downloads and the NPC skin pack |
| Easy NPC config | Story characters. Getting their custom skins to download automatically took manual setup as a server resource pack that players are required to accept. |
| playit.gg | A tunnel so friends can reach the server on Jack's laptop |
| OBS | Gameplay recording for the showcase video |
