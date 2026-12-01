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
- Jack manages the server laptop through **Tailscale**, a private, encrypted network that only his own signed-in devices can join.
- Admin access, such as file changes, restarts and updates, goes through that private network. It is never exposed to the public internet, and it's separate from the game tunnel.
- *(Jack: confirm this matches how you use Tailscale, and add anything else it's used for.)*

### 3. Whitelist: only invited players
- The server runs with a **whitelist** that is **enforced**. Even someone who has the address is turned away unless an admin has added their Minecraft username.
- New players ask Jack or Lauren to be added, and admins add them from inside the game.
- The server only accepts **genuine Minecraft accounts**: it runs in online mode, so Microsoft verifies every login.
- Admin (operator) rights go only to a small trusted group.

### 4. Data stays on the laptop
- **Lumina** runs on a local AI model (Ollama) on the server laptop. Player questions are answered there and aren't sent to an outside AI service. While Lumina is being tuned, her conversations are logged on the laptop for debugging. That logging will be switched off afterwards.
- **World backups** are taken by hand before every server change, so a bad update can be rolled back.

## Security layers at a glance

| Layer | What it protects against | Where it lives |
|---|---|---|
| playit.gg tunnel | Exposing the home IP address and opening router ports | playit agent on the laptop + playit.gg account |
| Tailscale | Admin access from the open internet | Jack's private tailnet |
| Enforced whitelist | Strangers who find the address | Minecraft server settings |
| Online mode | Fake or cracked accounts | Minecraft server settings |
| Limited operators | Players changing the world or the rules | Minecraft server settings |
| Local AI model | Player questions leaving the laptop | Ollama on the laptop |
| Manual backups | Losing the world to a bad change | Backup folder on the laptop |

## What we deliberately don't publish
- The laptop's IP address, the local port, or how playit.gg and Tailscale are configured.
- Whitelist names, operator names, account emails or any keys.
- Server config files. The repo holds the game content, not the server's settings.

**Known limits:** security depends on the playit.gg and Tailscale accounts staying protected, and the server is only online while the laptop runs it.
