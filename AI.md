# AI disclosure

The map conversions, build recipes, release tooling and documentation in this
repository were produced with AI: Anthropic's Claude (through Claude Code), with
some earlier builds by OpenAI's Codex. The
maintainer, Tristan Kennedy, chose the maps, directed the work, play-tested the
builds in Titanfall 2 and decides what is released. AI also ran most of the
in-game checks described in each map's README through an automated test harness.

The badge is a self-declaration. It is not a quality rating or a security review.

The Apex S3 Survival Games conversion and its local preparation/release tooling also used OpenAI's Codex. Its release contains map-authored geometry and scripts; game textures, native shader buffers and complete game scripts are rebuilt or patched from the player's own installations.

## The original, human-built maps

None of these levels were designed by AI. Each conversion starts from a map
built by people, and the originals are the place to see their work as intended:

| Conversion | Original | Author |
| --- | --- | --- |
| UMA (Minecraft) | [Planet Minecraft](https://www.planetminecraft.com/project/ru-titanfall-2-uma/) | BirthdayTrain, after Respawn's UMA |
| Glitch (Minecraft) | [Planet Minecraft](https://www.planetminecraft.com/project/glitch-titanfall-2/) | Oblivering, after Respawn's Glitch |
| Survival Games (Minecraft) | [Planet Minecraft](https://www.planetminecraft.com/project/the-original-survival-games-map/) | Vareide (unconfirmed) |
| Quake E1M1 | [Map source](https://github.com/fzwoch/quake_map_source) | John Romero / id Software |
| Jump Academy 2 (TF2) | [Tempus map server](https://static.tempus2.xyz/tempus/server/maps/jump_academy2_rc9.bsp.bz2) | Jump Academy community |
| Surf Utopia (surf_utopia_v3, TF2 build) | [fastdl.me map mirror](https://main.fastdl.me/maps/surf_utopia_v3.bsp.bz2) | surf_utopia_v3 authors (in-map credits; unconfirmed) |
| Nuke (CS2) | Counter-Strike 2 | Valve |
| Trainstation (HL2) | Half-Life 2 | Valve |

The tools that do the conversion live in a fork of MRVN-Radiant. The original,
human-built MRVN-Radiant is at
[MRVN-Radiant/MRVN-Radiant](https://github.com/MRVN-Radiant/MRVN-Radiant); the
fork's [AI disclosure](https://github.com/taskinoz/MRVN-Radiant/blob/respawn-format-research/AI.md)
describes what AI changed there.
