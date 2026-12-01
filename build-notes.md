# Build notes: hosting, access and security

How The Grey Plague server is reached and protected. This page describes each layer at the level a player or maintainer needs. On purpose, it leaves out anything that would help someone get around them: no IP addresses, no internal ports, no account names or keys, and no config files.

## How a player reaches the server

```
Player's PC ──▶ public playit.gg address ──▶ playit.gg relay ──▶ outbound tunnel ──▶ server laptop
                (the only thing shared)                       (started by the laptop)
```

### 1. Public address through a playit.gg tunnel
- Players join with one fixed address, `chords-myself.tun.ply.gg`. It's the only network detail we ever share.
- The address points at playit.gg's relay servers, not at the laptop. The laptop's home IP address never appears to players or in any of our documents.
- The laptop's playit agent opens the tunnel **outbound** to playit.gg and runs as a background service. Nothing on the home router was opened, and no port forwarding is set up, so there's no inbound port pointing at the house.
- Only Minecraft game traffic is carried. The tunnel forwards one game service and nothing else on the laptop.

### 2. Remote administration over Tailscale
- Jack reaches the server laptop remotely through **Tailscale**, a private, encrypted network that only his own signed-in devices can join.
- He uses it to start and stop the server, update the server and the modpack, and run backups.
- Admin access goes only through that private network. It's never exposed to the public internet, and it's separate from the game tunnel players use.

### 3. Whitelist: only invited players
- The server runs with a **whitelist** that is **enforced**. Even someone who has the address is turned away unless an admin has added their Minecraft username.
- New players ask Jack or Lauren to be added, and admins add them from inside the game.
- The server only accepts **genuine Minecraft accounts**: it runs in online mode, so Microsoft verifies every login.
- Admin (operator) rights go only to a small trusted group.
- *Whitelist, enforced whitelist and online mode were confirmed on the live server on Dec 1, 2026.*

### 4. Data stays on the laptop
- **Lumina** runs on a local AI model (Ollama) on the server laptop. Player questions are answered there and aren't sent to an outside AI service. While Lumina is being tuned, her conversations are logged on the laptop for debugging. That logging will be switched off afterwards.
- **World backups** are taken by hand before every server change, so a bad update can be rolled back.

## Lumina: how slow, failed and flagged answers are reviewed

Lumina runs on a small local model, so some answers will be slow, some will fail, and some will be wrong. The rpg_guide mod handles each case automatically and leaves a trail an admin can review.

### What the player sees
- Each player can have **one question waiting** at a time and is told their place in line.
- If no answer arrives in time, the player gets a friendly message: *"Lumina is resting right now. Try asking again in a moment."* They never see an error or a frozen screen.
- The model is loaded when the server starts and when a player joins, then kept warm while anyone is online, so the first question isn't slowed by a cold start.

### Automatic flags (the health log)
Only problems are recorded. Normal questions never are. Each flag is written with a timestamp to a health log on the server, and any admin online gets a short grey notice in chat.

| Flag | When it fires |
|---|---|
| **SLOW** | An answer took longer than 10 seconds. The player still gets it. |
| **TIMEOUT** | No answer within the time limit, 20 seconds by default. The player sees the "resting" message. |
| **OFFLINE** | The server can't reach the AI model at all, for example because Ollama isn't running. |
| **ERROR** | Anything else went wrong while asking. |
| **LONG_QUEUE** | More than 5 players are waiting at once. |

### Answers corrected before the player sees them
- **Guessed keys are removed.** The model sometimes invents keybinds even when told not to. Any sentence naming a key the player doesn't actually have bound is dropped, and the player is pointed to Options → Controls instead.
- **Clean-up.** Emoji and stray line breaks are stripped, and answers are kept to a single short paragraph.

### Review process for admins
1. **Watch for flags.** The in-chat notice says what happened and to whom. The health log keeps the history.
2. **Check the model.** An admin command checks whether the AI model is up and which model is loaded. OFFLINE flags usually mean Ollama needs restarting on the laptop.
3. **Reproduce the answer.** Admins can ask a test question, as themselves or as a given player, and see the raw answer with its time and length. Another command shows exactly what Lumina is told about a player, to explain a wrong answer.
4. **Reset if needed.** If old answers keep steering a player's journal the wrong way, an admin can clear that player's journal.
5. **Fix and retest.** Fixes go into Lumina's instructions or her notes. Repeated SLOW or TIMEOUT flags mean shortening the prompt, raising the time limit, or switching to the faster backup model. Then repeat step 3.
6. **Conversation log (tuning only).** While Lumina is being tuned, every question and answer is also logged on the laptop so wrong answers can be found and fixed. It's off by default, because questions are private, and it will be switched off when tuning ends.

## Security layers at a glance

| Layer | What it protects against | Where it lives |
|---|---|---|
| playit.gg tunnel | Exposing the home IP address and opening router ports | playit agent on the laptop + playit.gg account |
| Tailscale | Admin access from the open internet | Jack's private tailnet |
| Enforced whitelist | Strangers who find the address | Minecraft server settings |
| Online mode | Fake or cracked accounts | Minecraft server settings |
| Limited operators | Players changing the world or the rules | Minecraft server settings |
| Local AI model | Player questions leaving the laptop | Ollama on the laptop |
| Lumina health log and answer filter | Silent failures and made-up keybinds | rpg_guide mod on the server |
| Manual backups | Losing the world to a bad change | Backup folder on the laptop |

## What we deliberately don't publish
- The laptop's IP address, the local port, or how playit.gg and Tailscale are configured.
- Whitelist names, operator names, account emails or any keys.
- Server config files. The repo holds the game content, not the server's settings.

**Known limits:** security depends on the playit.gg and Tailscale accounts staying protected, and the server is only online while the laptop runs it.
