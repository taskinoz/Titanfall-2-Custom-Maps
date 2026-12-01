# Survival Games (Minecraft) — Apex Season 3

![AI-assisted conversion](../../.github/badges/ai-generated.svg)

Vareide's [Original Survival Games map](https://www.planetminecraft.com/project/the-original-survival-games-map/), converted with [MRVN-Radiant](https://github.com/taskinoz/MRVN-Radiant). The original level was human-built; the conversion, scripts and tooling were made with AI. See [AI.md](../../AI.md).

Version **0.3.0**, level `mp_mrvn_minecraft_survival_games`, for **Apex S3 / R5Reloaded SDK 2.3**. This is separate from the [Northstar port](../minecraft-survival-games). It does not support current online Apex or R5Flowstate's Season 30 client.

The 1,001-block-wide selection retains the island, caves, transparent glass enclosure and interior glass, with nearest-neighbour Minecraft textures. All 125 chest containers use native bin interaction: one weapon plus ammo per single, two plus ammo per double, with opening/closing lids and no refill. Four iron doors use Apex door entities. Waiting and legend-selection cameras face the cornucopia. The dropship flies at Z=8192.

## Download and prepare

Download the player payload and optional editable source from the [0.3.0 release](https://github.com/taskinoz/Titanfall-2-Custom-Maps/releases/tag/minecraft-survival-games-apex-s3-v0.3.0).

**The player payload requires local asset preparation.** It contains the converted geometry and map-authored scripts, but no extracted game textures, native shader buffers or complete R5 game scripts. These are read from your own Minecraft and R5Reloaded files at preparation time. Do not extract the payload directly over your game and try to load it before preparing it.

You need Python 3.10+ with `numpy` and `Pillow`, the MRVN-Radiant converter at the revision in `build.json`, RePak, and [r5-model-compiler](https://github.com/taskinoz/r5-model-compiler). Supply your official Minecraft Java 1.20.6 client JAR. Use a decompressed copy of your R5Reloaded `mp_lobby.rpak` for `--world-rpak`, and `common_mp.rpak` for `--model-rpak`; RSX's decoder can decompress copies without modifying the installed originals.

After extracting the player ZIP to `PAYLOAD`, run:

```powershell
python maps/minecraft-survival-games-apex-s3/prepare.py --mrvn MRVN_CHECKOUT --payload PAYLOAD --jar MINECRAFT_1_20_6.jar --world-rpak MP_LOBBY_DECODED.rpak --model-rpak COMMON_MP_DECODED.rpak --compiler R5_MODEL_COMPILER/build/r5studiomdl.exe --repak REPAK.exe --game R5RELOADED --output NEW_OUTPUT
```

This writes `NEW_OUTPUT/package`, including locally rebuilt RPaks and patched copies of three installed R5 scripts. Keep its originals backed up; only this map's behaviour is changed. If the profile was already patched, add `--script-backups ORIGINAL_BACKUP_DIRECTORY` with the three `*.original.*` files from its earlier preparation. With the game closed, repeat the command using a new output directory and `--install` to install automatically, or copy the completed package into R5Reloaded, retaining its directory structure.

The installed R5Reloaded profile needs Canyonlands mu1, World's Edge, `common_flowstate_small` and `flowstate_all_loot`. Load with `map mp_mrvn_minecraft_survival_games tdm` or the installed Survival playlist. This package is not a Northstar mod and is not published to Northstar Thunderstore.

## Validation and limits

The original prepared 0.3.0 build loaded in rendered TDM and Survival sessions. World/prop collision, lighting, glass, cameras and scripted door opening/closing were checked. The earlier chest test opened all 124 singles with two items each; pickup and close/reopen checks preserved remaining loot. The compiler regression reported 78 passing cases and the then-current unit suite 386.

Door use-key/controller interaction, multiplayer balance and a second map load in the same client remain unverified. The harness also timed out when switching between stock maps. The waiting screen displays the raw level token. Iron-door windows have opaque backing; water has no swimming simulation. This is a preview, not the original Minecraft ruleset.

Minecraft assets belong to Mojang/Microsoft; Apex assets to Respawn/EA; the original map remains credited to its author. No third-party licence is granted by this conversion. The original world and all game installations must be obtained separately.

The source ZIP contains the editable map and conversion metadata. This directory records the generated placements and material names; `prepare.py` builds the private asset package. Full conversion instructions and runtime evidence are in [MRVN-Radiant's notes](https://github.com/taskinoz/MRVN-Radiant/blob/respawn-format-research/docs/respawn/RESPAWN_MINECRAFT_APEX.md).
