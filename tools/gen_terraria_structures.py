#!/usr/bin/env python3
"""Generate the structures translated from the Terraria Khemet mod: templates, worldgen data and chest loot.

    python3 tools/gen_terraria_structures.py

Templates come from tools/from_blueprint.py (the 3D translation of the blueprints in tools/blueprints/structures.json). Each Terraria chest entry becomes
its own loot pool with a random_chance of 1/denom (or `chance`) and a uniform count, so the odds match. Terraria items map to this mod's items where
they exist, otherwise to the nearest vanilla item (ITEMS). Stdlib only.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import from_blueprint as fb  # noqa: E402
from shadwlib import translate  # noqa: E402

LANGFILE = HERE / "terraria_structures_lang.json"
ITEMS = {
    "vanilla:GoldCoin": "minecraft:gold_nugget", "vanilla:GoldBar": "minecraft:gold_ingot", "vanilla:Bone": "minecraft:bone",
    "vanilla:HealingPotion": ("potion", "minecraft:healing"), "mod:SunstoneShard": "khemet:sunstone_powder",
    "mod:ScarabCharm": "khemet:ankh",           # no scarab charm item yet: the ankh is the mod's charm-like relic
    "mod:CursedCartouche": "khemet:ibis_quill",  # a cartouche is an inscription; the ibis quill is the nearest writing item here
    "mod:Khopesh": "khemet:khopesh",
}
DESERT = ["minecraft:desert"]
DUNES = ["minecraft:desert", "#minecraft:is_badlands"]
# id: (spacing, separation, salt, biomes, step, terrain_adaptation, max_distance_from_center, spawn_overrides)
CFG = {
    "GrandPyramid": (64, 22, 8123421, DESERT, "surface_structures", "beard_thin", 80, {}),
    "GreatSphinx": (56, 18, 8123422, DESERT, "surface_structures", "beard_thin", 60, {}),
    "ObeliskCourt": (40, 14, 8123423, DESERT, "surface_structures", "beard_thin", 48, {}),
    "SandMaze": (44, 14, 8123424, DUNES, "underground_structures", "none", 64, {}),
    "ScarabWatchtower": (28, 10, 8123425, DESERT, "surface_structures", "beard_thin", 40, {}),
    "PylonGate": (36, 12, 8123426, DESERT, "surface_structures", "beard_thin", 48, {}),
    "OasisShrine": (30, 10, 8123427, DESERT, "surface_structures", "beard_thin", 40, {}),
    "StepPyramid": (52, 18, 8123428, DESERT, "surface_structures", "beard_thin", 64, {}),
    "BuriedVaultOne": (24, 8, 8123429, DESERT, "underground_structures", "none", 40, {}),
    "BuriedVaultTwo": (26, 8, 8123430, DESERT, "underground_structures", "none", 40, {}),
    "BuriedVaultThree": (28, 8, 8123431, DESERT, "underground_structures", "none", 40, {}),
}

if __name__ == "__main__":
    print("terraria structures written:", ", ".join(translate.generate(fb, CFG, ITEMS, HERE.parent, LANGFILE)))
