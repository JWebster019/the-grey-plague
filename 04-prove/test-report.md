# Test report

> **Status: all tests run.** The before/after pair passed on Dec 1. Both workflows ran on Dec 3, 2026. Workflow 1 passed every step. Workflow 2 failed on the first run and passed on a retry: it found a real gap for new players (details below). Claude ran both workflows itself in the Claude desktop app, using computer use to drive the real game client, connected to the live server. Screenshots are the agent's captures, shrunk to half size.

## Environment
- Client: CurseForge "RPG Template" instance, Minecraft Java 1.21.1, NeoForge 21.1.259 (37 mods)
- Client mods: rpg_guide 0.2.0, rpg_assets 1.0.0, rpg_keys 1.0.0
- Server: the server laptop, NeoForge 21.1.259, deployed from branch `claude/project-thread-m1fo4t`. Its newest dialogue build is commit `3fdfc5f`, from Nov 30.
- Test machine and account: teammate Lauren's PC and her operator account, laurendian1, with her approval. Her progress was reset with `rpg:dev/reset_me` for Workflow 1.
- Date and time: Dec 3, 2026, 2:32 to 3:02 PM Central

---

## Workflow 1: a new player joins and starts the story

**Why it matters:** this is the getting-started guide's main path (Part 2), so the test also checks the guide.

| # | Step | Expected | Actual | Pass/Fail | Evidence |
|---|---|---|---|---|---|
| 1 | Reset the account (`/function rpg:dev/reset_me`), quit, and look at the title screen | Main menu loads, no missing-mod screen | Reset confirmed in chat. The title screen shows Minecraft 1.21.1 and NeoForge 21.1.259 (37 mods), with no missing-mod screen | Pass | [J1-1](evidence/run-2026-12-03/J1-1-menu.jpg) |
| 2 | Multiplayer → join the server address | Resource pack prompt, then you spawn in Brindle | The pack had been accepted before, so it loaded without a prompt. Spawned in Brindle next to Herald Tobin, holding only the quest book | Pass | [J1-2](evidence/run-2026-12-03/J1-2-spawn.jpg) |
| 3 | Open the quest book (button in the inventory screen) | Welcome quest visible | FTB Quests opened with the first quest, "Answer the Summons" ("A new arrival."), highlighted and the rest locked | Pass | [J1-3](evidence/run-2026-12-03/J1-3-quests.jpg) |
| 4 | Talk to Herald Tobin | Dialogue opens, first quest moves on | "Welcome to Brindle, laurendian1! Herald Tobin, at your service..." Clicking "I've come to answer the Queen's call." showed the toast "Quest completed! Answer the Summons" | Pass | [J1-4](evidence/run-2026-12-03/J1-4-tobin.jpg), [toast](evidence/run-2026-12-03/J1-4b-quest-completed.jpg) |
| 5 | Press K, pick a class | Class tree opens, starter kit given, Path quest completes | 8 classes and 1 point shown. Picked Mage: "Quest completed! Path of the Mage", a Mage tab appeared, and a leather tunic and 2 healing potions arrived | Pass | [J1-5](evidence/run-2026-12-03/J1-5-class.jpg), [kit](evidence/run-2026-12-03/J1-5b-starter-kit.jpg) |
| 6 | Press G, ask "What should I do next?" | Lumina's journal opens and answers | "Next, talk to Herald Tobin by the bridge (x 164, z -580) to ask about the Crown's purse." | Pass | [J1-6](evidence/run-2026-12-03/J1-6-lumina.jpg) |

![Lumina answers in her journal](evidence/run-2026-12-03/J1-6-lumina.jpg)

## Workflow 2: waystone travel charges coins

| # | Step | Expected | Actual | Pass/Fail | Evidence |
|---|---|---|---|---|---|
| 1 | Note wallet balance (V) | Balance shown | "No wallet equipped to your wallet slot. Cannot open wallet." The account had 440 copper's worth of coins loose in its inventory and no wallet | **Fail** | [J2-1](evidence/run-2026-12-03/J2-1-wallet-before.jpg), [inventory](evidence/run-2026-12-03/J2-1b-inventory-before.jpg) |
| 2 | Travel between two found waystones (Old Mott → Brindle, 1717 blocks) | Teleport succeeds | Refused: "You need 3 Blue 9 Green to travel there" (39 copper), even with 440 copper in the inventory | **Fail** | [J2-2](evidence/run-2026-12-03/J2-2-travel-refused-with-coins.jpg) |
| 2, retry | Same, after giving a copper wallet, equipping it in the wallet slot and moving the coins in | Teleport succeeds | Teleported to Brindle | Pass | [wallet before](evidence/run-2026-12-03/J2-1-retry-wallet-before.jpg) |
| 3 | Check wallet again | Balance drops by 5 copper + 2 per 100 blocks; XP unchanged | 440 → 401: **charged 39 = 5 + 2 × 17**. XP level 11 before and after | Pass | [J2-3](evidence/run-2026-12-03/J2-3-wallet-after.jpg) |
| 4 | Try with an empty wallet | Travel refused with a message | All coins moved to a chest. Brindle → Old Mott refused with "You need 3 Blue 9 Green to travel there." Coins and wallet put back, chest removed | Pass | [J2-4](evidence/run-2026-12-03/J2-4-refused.jpg) |

(This client shows coins as rupees: Green = 1 copper, Blue = 10, Red = 100.)

**What the failure means:** coins only count when they're inside a wallet worn in the wallet slot. The price is right, but a new player carrying coins without a wallet can't travel, and the message says how much they need without mentioning the wallet. That's a real gap for this guide's audience. The fix is either a line in the guide ("put your coins in a wallet and wear it") or a clearer refusal message. **Not fixed yet.**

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
- **Travel needs a worn wallet** (Workflow 2). Not fixed yet. The waystone menu also doesn't show the price before you pick a destination.
- **The G key has three jobs** in this client: Lumina's journal, Curios and a JourneyMap toggle. The journal still opened during the test.
- **Lumina's journal keeps its history** after `rpg:dev/reset_me`.
- **The test harness:** computer-use clicks turned the camera, so the agent bound "use" to H, faced each character with `/tp` and pressed H. It reset the key afterwards. A player who hasn't sworn to a faction can't leave Brindle, so Workflow 2 ran while the account had a faction tag.
- **One machine, one account.** The run used a teammate's PC rather than the main test desktop.
