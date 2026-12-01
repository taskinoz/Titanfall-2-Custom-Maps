#!/usr/bin/env python3
"""Build private texture paks and patch owned R5 scripts for the released map.

No game textures, shader buffers or complete game scripts are distributed.
Requires Python 3.10+, numpy and Pillow, plus the tools named in README.md.
"""
import argparse
import json
from pathlib import Path
import shutil
import sys
from types import SimpleNamespace


def prepare(args):
    for name, value in vars(args).items():
        if isinstance(value, Path):
            setattr(args, name, value.resolve())
    sys.path.insert(0, str(args.mrvn.resolve() / 'tools/respawn'))
    import build_minecraft_apex as port
    import build_minecraft_chest_models as models
    import build_minecraft_ports as minecraft
    from package_minecraft_chests import package_chests, install_shared, SHARED, CAMERA, SELECT
    from rpak_apex import ApexRPak
    import stage_r5_map
    root = Path(__file__).resolve().parent
    args.output.mkdir(parents=True, exist_ok=False)
    package = args.output / 'package'
    shutil.copytree(args.payload / 'package', package)
    names = json.loads((root / 'materials.json').read_text())
    world = args.output / 'world'
    world.mkdir()
    pak = port.material_pack(minecraft.Models(args.jar), set(names), world,
                             ApexRPak(args.world_rpak), args.repak)
    target = package / 'paks/Win64' / (port.LEVEL + '.rpak')
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(pak, target)
    model_output = args.output / 'models'
    models.build(SimpleNamespace(compiler=args.compiler, repak=args.repak,
                                jar=args.jar, apex_rpak=args.model_rpak,
                                output=model_output))
    if args.script_backups:
        for shared in (SHARED, CAMERA, SELECT):
            name = Path(shared).stem + '.original' + Path(shared).suffix
            shutil.copyfile(args.script_backups / name, args.output / name)
    package_chests(package, model_output, root / 'chest-placements.json',
                   args.game, root / 'door-placements.json')
    if args.install:
        stage_r5_map.install(package, args.game)
        install_shared(package, args.game)
    return package


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('mrvn', 'payload', 'jar', 'world-rpak', 'model-rpak',
                 'compiler', 'repak', 'game', 'output'):
        p.add_argument('--' + name, type=Path, required=True)
    p.add_argument('--install', action='store_true', help='close the game first')
    p.add_argument('--script-backups', type=Path,
                   help='original-script backup directory when updating a previously patched profile')
    print(prepare(p.parse_args()))
