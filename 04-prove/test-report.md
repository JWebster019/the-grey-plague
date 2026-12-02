# Test report

> **Status: the before/after pair is complete (pass); the two workflows are planned.** Nothing has been run yet. The tests will be run by Claude operating the real game client on Jack's desktop (computer use), connected to the live server. Results, versions and evidence get filled in when they run.

## Environment (fill in at run time)
- Client: CurseForge "RPG Template" instance, Minecraft Java 1.21.1, NeoForge ___
- Client mods: rpg_guide 0.2.0, rpg_assets 1.0.0, rpg_keys 1.0.0
- Server: the server laptop, NeoForge 21.1.259, deployed from branch `claude/project-thread-m1fo4t` (game repo commit ___)
- Test account: ___ (fresh progress, reset with `rpg:dev/reset_me`)
- Date/time: ___

---

## Workflow 1: a new player joins and starts the story

**Why it matters:** this is the getting-started guide's main path (Part 2), so the test also checks the guide.

| # | Step | Expected | Actual | Pass/Fail | Evidence |
|---|---|---|---|---|---|
| 1 | Launch RPG Template from CurseForge | Main menu loads, no missing-mod screen | | | |
| 2 | Multiplayer → join the server address | Resource pack prompt, then you spawn in Brindle | | | |
| 3 | Open the quest book (button in the inventory screen) | Welcome quest visible | | | |
| 4 | Talk to Herald Tobin | Dialogue opens, first quest moves on | | | |
| 5 | Press K, pick a class | Class tree opens, starter kit given, Path quest completes | | | |
| 6 | Press G | Lumina's journal opens and answers a question | | | |

## Workflow 2: waystone travel charges coins

| # | Step | Expected | Actual | Pass/Fail | Evidence |
|---|---|---|---|---|---|
| 1 | Note wallet balance (V) | Balance shown | | | |
| 2 | Travel between two found waystones | Teleport succeeds | | | |
| 3 | Check wallet again | Balance drops by the price in `rpg_travel.properties` (5 copper + 2 per 100 blocks); XP unchanged | | | |
| 4 | Try with an empty wallet | Travel refused with a message | | | |

---

## Before/after comparison: story character skins (Easy NPC)

**The problem:** Easy NPC skins aren't built into the server. The server only tells each player's game the *name* of a character's skin, and the image itself has to come from the player's side. A player who doesn't have the image sees a magenta and black placeholder, as Tobin shows below.

**The fix:** players now get the skin images in one of two ways, so nobody is left with the placeholder:

1. **From the install instructions.** Our `rpg_assets` mod, one of the three custom mods in the guide, carries every skin image (PR #10, Nov 6).
2. **Automatically on first join.** The server requires a resource pack holding the same skins, hosted in a separate public repository. The game downloads it the first time a player joins (since Nov 8).

| | Before | After |
|---|---|---|
| Evidence | ![Herald Tobin shown as a magenta and black placeholder](evidence/before-tobin-missing-skin.png) | ![Herald Tobin in his painted skin: red cap, blue tabard with a gold emblem](evidence/after-tobin-skin.png) |
| What it shows | Tobin's name tag above a magenta and black block: the skin image is missing | Same character beside the same house in Brindle, wearing his painted skin: red cap, blue tabard with a gold emblem |
| Captured | Phone photo of the screen, Nov 6, 2026, when the bug happened (contemporaneous). The Windows taskbar is cropped out; the image is otherwise unedited. | In-game capture, Dec 1, 2026, cropped to Tobin and the HUD; otherwise unedited. |
| Conditions | Client without the skin images (before rpg_assets or the server resource pack existed) | Jack's current client with the modpack, connected to the live server |

**Result: pass.** On Nov 6 the skin image was missing and Tobin showed as a placeholder. On Dec 1 the same character shows his painted skin. The fix covers every story character made with Easy NPC, not only Tobin, because they all get their skins the same two ways. The "before" photo was taken when the bug happened, so it's contemporaneous evidence, not a recreation.

## Remaining failures and limits
_Fill in after the runs._
