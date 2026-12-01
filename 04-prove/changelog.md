# Changelog

Every entry below comes from the git history of the game repository, [JWebster019/RPG-Minecraft](https://github.com/JWebster019/RPG-Minecraft). Each one cites a commit hash or pull request.

**How to read this.** The project has no version tags, so entries are grouped by date. `main` holds the work up to Oct 29 (PRs #1–#8). Everything from Nov 4 onward sits in open pull requests (#9–#16) that build on each other. That work is already running on the live server, which was deployed from those branches. Generated Dec 1, 2026 from all branches. See [changelog-update-prompt.md](changelog-update-prompt.md) to add new entries.

---

## Late November: the full story (Nov 19 – Nov 30)

### Added
- **The Reveal and the ending**: the Mire, the ledger, the truce, Vane Manor, the epilogue and a shared estate for every finisher. Also adds Brindle villagers' reactions and test shortcuts. `2eec3c1` (Nov 29, PR #13)
- **rpg_keys** client mod: sets the pack's key layout so nothing clashes (R wheel, Q cast, V wallet, G journal, K tree). `c4ca1a9` (Nov 29)
- **Act I field work**: Ashby's three Purifier jobs and Tam's Riverhouse ward. `9026b1e` (Nov 23)
- **Crossroads halls**: Hedra and the High Healer give Act I orders in person. `21e1d82` (Nov 23)
- **Highcrest trainers**: eight class trainers and Jory Flint, one task each. `455f1df` (Nov 22)
- **In-game ability help** for each class. `895a07e` (Nov 23)
- **Brindle after dawn**: Lauren's lines, the chained villager Odo, and NPCs who come and go with the story. `17c7570` (Nov 19)
- **Quill's notebook**, a book on the archive desk for the Mage task. `cb260c6` (Nov 23)

### Improved
- **Faction camps** stand closer together on a cleared meadow, and the Merciful take the higher ground. `21fa946`, `3fdfc5f` (Nov 30, PR #16)
- **Trainer tasks** tell you in chat to go back to the trainer once a task is done. `b71b740` (Nov 24)
- **Trainer quests** moved into the Choosing a Side chapter, and Quill's notebook works before you talk to Quill. `c3cb1b9` (Nov 23)
- **Test shortcuts and `reset_me`** now set the quest book to match, using hidden helper quests. `2b6779c`, `7e56e91` (Nov 29)
- **Marigold's night line** matches the night: dawn only comes once every wave is down. `73a6536` (Nov 23)

### Fixed
- **The Merciful trial** needs a real cure again after a reset, because the Zombie Doctor advancement is now revoked. `2271483` (Nov 30)
- **Reveal books** (the deed and the ledger) failed to load because of unescaped backslashes. `71c1d0c` (Nov 29)
- **Test shortcuts** re-make the class spell book when you switch class. `89246ce` (Nov 29)
- **Playtest fixes**: the quest compass looped, the night goal was wrong, and the path from oath to the Crossroads now runs in one line. `c83d4a8` (Nov 23)
- **The cast key is Q**, so the wallet keeps V. `48f5a4e` (Nov 23)

---

## Mid November: systems (Nov 8 – Nov 13)

### Added
- **Lumina, the AI companion** (`rpg_guide` mod): a journal screen (G), answers from a local Ollama model, and awareness of the player's real class, spells, mana and gear. `5c3ed86` → `d2d644f` (Nov 9–10, PR #12)
- **Story-reactive dialogue**: every NPC follows the player's place in the story. `065b6c1` (Nov 9, PR #13)
- **Currency**: the Coin and Purse quest, coin quest rewards, Tobin's purse and bankers. `3502036` (Nov 8, PR #11)
- **General Store**: a persistent shop in `/lcterminal` with 16 trades. `03773be` (Nov 8)
- **Waystone travel costs coins instead of XP** (`rpg_travel` mod). `1cc1011` (Nov 10, PR #14)
- **Class trees v2**: 49-node trees, class spell books, passives and paid resets. `7215bf5` (Nov 10, PR #15)

### Improved
- **Lumina** loads the model when a player joins and keeps it warm. `6e34da2` (Nov 10)
- **Lumina** gets real mod knowledge: the mod list, recipes and better notes. `b2488c5` (Nov 10)
- **General Store** catalog trimmed (return scroll, bed and bucket dropped; arrow stacks added). `559a48a` (Nov 9)

### Fixed
- **Lumina** no longer guesses keybinds: guessed keys are dropped from her answers in code. `9bd6e30` (Nov 9)
- **Lumina** reaches Ollama on 127.0.0.1 and shows the real connection error. `597504d` (Nov 9)
- **Class XP config** and the reset mod's build classpath. `ab62f5b` (Nov 13)
- **Coin and Purse** uses the server's reassigned quest IDs. `f03bfdd` (Nov 8)

---

## Early November: multiplayer (Nov 4 – Nov 6)

### Added
- **Multiplayer rules**: adventure mode in Brindle, a shared night, a regrowing field, and per-player resets. `b71826b` (Nov 4, PR #9)
- **Painted skins** for all 13 story NPCs. `84adf29` (Nov 6, PR #10)
- **Quest Compass** to the next area. Faction camps leave once nobody needs them. `178ded0` (Nov 6)

### Improved
- **The Night It Hits**: the next wave comes as soon as the last one falls. `820af66` (Nov 5)
- **Ranger** gets an Infinity longbow and a quiver that never runs dry. `48aaa7c` (Nov 5)

### Fixed
- **Kill counts** no longer get stuck in multiplayer for Marigold's Vermin and The Night It Hits. `42b4b08` (Nov 5)
- **Bram's field** replants itself, and Odo takes back coal and sticks. `0df1363` (Nov 5)

---

## October: foundations (Oct 11 – Oct 29), merged to `main`

### Added
- **Base pack**: NeoForge 1.21.1 with the core mods, the setup guide and the `rpg-template` world. `fdc6650`, `ea9fb2a`, `06be727` (Oct 11)
- **Mod log**. `8839528` (Oct 12, PR #1)
- **Class picker and 8 class skill trees** (Pufferfish's Skills). `7bab36e` (Oct 17, PR #2)
- **Main story quests** for the plague and faction storyline. `b317dba` (Oct 17, PR #3)
- **Easy NPC and the world design doc**, with Falcon's Rock as the base map. `42944d5`, `1f3f944` (Oct 19, PRs #4–#6)
- **Herald Tobin**, a new-player welcome and a test reset. `7bb42e2` (Oct 25)
- **Story NPCs place themselves** automatically. `1eac3bc` (Oct 25)
- **Shared project journal**. `944fff3` (Oct 25)
- **Brindle villagers you can talk to**, and a waystone to find. `918a782` (Oct 29)
- **Quest art as an always-on mod** instead of a resource pack. `9707528` (Oct 28, PR #8)

### Improved
- **Players stay in Brindle until they join a faction**; the faction camps recruit them. `870feaa` (Oct 22, PR #7)
- **Brindle tutorial** says where everything is and hands over what's needed. `d53f4de` (Oct 29)
- **Casters start with spells.** `eb793c5`, `90819ed` (Oct 29)
- **Quest rewards** are paid in gold instead of emeralds. `689de44` (Oct 17)

### Fixed
- **Class Path quests** use FTB Quests' gamestage task type. `b41acc8` (Oct 22)
- **The other class Paths** hide once one is completed. `fb9253e` (Oct 22)
- **Faction camps** complete quest steps with tags instead of `change_progress`. `d2c44a2` (Oct 28)
- **Brother Tam's cured villager** clears when the camps reset. `85e5212` (Oct 29)
- **Sodium pinned to 0.6.x** after a crash with Iris 1.8.12. `69d25c7` (Oct 12)

---

## Known issues (as of Dec 1, 2026)
- **Queen Elsabet** stands at a temporary spot for the final audience, until the throne-room coordinates are set. (Source: PR #13 notes, Nov 29)
- **Old quest progress can block "Choose Your Side"** for players who finished it before the quest reset existed. Fix: `/ftbquests change_progress <name> reset 1C53F7DEBA2C87D5`. (Source: playtest, Nov 29)
- **Branches aren't merged.** PRs #9–#16 are still open, so `main` doesn't match what the server runs.
- **Stages 5–8 haven't had a full playtest**: Highcrest, Act I, the Reveal and the ending.
- **Lumina's conversation logging** is on while she's being tuned. It should be turned off afterwards.
