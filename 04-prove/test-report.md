# Test report

> **Status: plan only.** Nothing has been run yet. The tests will be run by Claude operating the real game client on Jack's desktop (computer use), connected to the live server. Results, versions and evidence get filled in when they run.

## Environment (fill in at run time)
- Client: CurseForge "RPG Template" instance on DESKTOP-DULQG4I, Minecraft Java 1.21.1, NeoForge ___
- Client mods: rpg_guide 0.2.0, rpg_assets 1.0.0, rpg_keys 1.0.0
- Server: JWeb-LaptopSrv, NeoForge 21.1.259, deployed from branch `claude/project-thread-m1fo4t` (game repo commit ___)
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

## Before/after comparison

**Candidate (needs Jack's OK):** the fix "reset_me: revoke the Zombie Doctor advancement" (`2271483`, Nov 30).
- **Before:** after a reset, the Merciful trial completes on its own, with no real cure, for a player who already earned the advancement.
- **After:** same steps with the fix deployed. The trial waits for a real cure.
- The fix isn't on the server yet (per Nov 29 notes), so the "before" can be captured now and the "after" right after deploying it. Same account, same steps.

**Alternative if that's too risky:** compare Waystone travel under two price settings, or the faction camps before and after the Nov 30 move, using matched screenshots from the same spot.

## Remaining failures and limits
_Fill in after the runs._
