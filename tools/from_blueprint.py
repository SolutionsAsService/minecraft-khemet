#!/usr/bin/env python3
"""Khemet's translation of the Terraria Khemet structures into Minecraft 3D templates (side-view blueprint -> 3D).

The converters are in shadwlib/blueprint.py and the per-kind builders in shadwlib/kinds.py. This file is Khemet's part: the palette (Terraria tile ->
block), names and descriptions. Blueprints come from tools/blueprints/structures.json, a snapshot of the Terraria generator's output
(tools/snapshot_blueprints.py refreshes it), so this repo builds without the Terraria one.

Block mapping: SphinxLimestone and PharaohBrick the mod's white limestone and polished pharaoh stone (weathered and cracked variants mixed in), GoldenSandstone the
mod's golden sandstone with cut sandstone, HieroglyphBrick the mod's hieroglyph bricks, LapisInlay lapis blocks with gold-inlaid tile, MudBrick mud bricks, RoseGranite
polished granite, spikes pointed dripstone.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from shadwlib import kinds  # noqa: E402
from shadwlib.kinds import mc, mix, pick  # noqa: E402
from shadwlib.structure import state  # noqa: E402

NS = "khemet"
SNAP = json.loads((HERE / "blueprints/structures.json").read_text(encoding="utf-8"))
NAMES = {"GrandPyramid": ("grand_pyramid", "Grand Pyramid"), "GreatSphinx": ("great_sphinx", "Great Sphinx"), "ObeliskCourt": ("obelisk_court", "Obelisk Court"),
         "SandMaze": ("sand_maze", "Sand Maze"), "ScarabWatchtower": ("scarab_watchtower", "Scarab Watchtower"), "PylonGate": ("pylon_gate", "Pylon Gate"),
         "OasisShrine": ("oasis_shrine", "Oasis Shrine"), "StepPyramid": ("step_pyramid", "Step Pyramid"),
         "BuriedVaultOne": ("buried_vault_one", "Buried Vault I"), "BuriedVaultTwo": ("buried_vault_two", "Buried Vault II"),
         "BuriedVaultThree": ("buried_vault_three", "Buried Vault III")}
SNAKE = {k: v[0] for k, v in NAMES.items()}
VARIANTS = {k: (1 if k in ("GrandPyramid", "SandMaze") or k.startswith("BuriedVault") else 2) for k in NAMES}
DESC = {
    "GrandPyramid": ("A hollow stepped pyramid of limestone and golden sandstone with a gate hall, a long gallery and a throne room, chests along the way and a treasure vault. Deserts.", "Lathed, then hollowed to a shell."),
    "GreatSphinx": ("A recumbent sphinx of limestone with a gold-and-lapis headdress, hollow inside: a chamber in the body, a tunnel to the paws and a vault, joined by a ladder. Deserts.", "Extruded 17 deep with a narrow head."),
    "ObeliskCourt": ("A sunken court of rose granite with a tall central obelisk, four smaller ones at the corners and a stair shaft down to a cache of two chests. Deserts.", "Lathed; the small obelisks placed by hand."),
    "SandMaze": ("A buried labyrinth of sandstone corridors four blocks high with chests in the dead ends and a great chest at the centre, reached by a ladder shaft under a small cairn. Deserts, underground.", "Raised from the floor plan."),
    "ScarabWatchtower": ("A mud-brick lookout with an open top, a ladder up the shaft and a chest at each end. Deserts.", "Lathed."),
    "PylonGate": ("Two sandstone pylons joined by a lintel over a wide gate, each hollow with a chest. Deserts.", "Extruded."),
    "OasisShrine": ("A ruined court of pharaoh stone round a stair down to a sunken chamber with three relic chests. Deserts.", "Extruded, then weathered."),
    "StepPyramid": ("A stepped ziggurat with a sanctum inside and a small temple on top, two chests in the sanctum and one at the apex. Deserts.", "Lathed, then hollowed to a shell."),
    "BuriedVaultOne": ("A sealed sandstone vault buried in the dunes: a pillared hall with a spike bed and two chests, reached by a ladder shaft from the surface. One of three with different fallen pillars.", "Extruded; a shaft to the surface."),
    "BuriedVaultTwo": ("The second buried vault: the same hall with other fallen pillars.", "Extruded; a shaft to the surface."),
    "BuriedVaultThree": ("The third buried vault: the same hall with other fallen pillars.", "Extruded; a shaft to the surface."),
}

K = lambda name, **props: state(f"khemet:{name}", **props)  # noqa: E731
LIME = lambda moss=8, crack=8: mix(K("white_limestone"), (moss, K("weathered_pyramid_stone")), (crack, K("cracked_temple_stone")))  # noqa: E731
GOLD = pick((72, K("golden_sandstone")), (28, mc("cut_sandstone")))
HIERO = pick((70, K("hieroglyph_bricks")), (30, K("hieroglyph_stone")))
LAPIS = pick((70, mc("lapis_block")), (30, K("gold_inlaid_tile")))
PHARAOH = mix(K("polished_pharaoh_stone"), (10, K("weathered_pyramid_stone")), (8, K("cracked_temple_stone")))
SANDSTONE = mix(mc("sandstone"), (30, mc("cut_sandstone")), (10, mc("smooth_sandstone")))
MUD = pick((65, mc("mud_bricks")), (35, mc("packed_mud")))
GRANITE = pick((60, mc("polished_granite")), (25, mc("granite")), (15, mc("red_sandstone")))
PLANKS = mc("jungle_planks")
SPIKE = mc("pointed_dripstone", thickness="tip", vertical_direction="up", waterlogged="false")


def palette(sid):
    if sid == "GrandPyramid":
        return {"B": LIME(10, 10), "G": GOLD, "H": HIERO, "L": LAPIS, "K": SPIKE, "p": PLANKS}
    if sid == "GreatSphinx":
        return {"B": LIME(6, 6), "G": GOLD, "H": HIERO, "L": LAPIS, "p": PLANKS}
    if sid == "ObeliskCourt":
        return {"B": GRANITE, "G": GOLD, "H": HIERO, "L": SANDSTONE, "p": PLANKS}
    if sid == "ScarabWatchtower":
        return {"B": MUD, "G": GOLD, "H": HIERO, "L": LAPIS, "p": PLANKS}
    if sid == "PylonGate":
        return {"B": LIME(6, 6), "G": GOLD, "H": HIERO, "L": LAPIS, "p": PLANKS}
    if sid == "OasisShrine":
        return {"B": PHARAOH, "G": GOLD, "H": HIERO, "L": LAPIS, "floor": pick((45, K("weathered_pyramid_stone")), (55, mc("cut_sandstone")))}
    if sid == "StepPyramid":
        return {"B": PHARAOH, "G": GOLD, "H": HIERO, "L": LAPIS, "p": PLANKS}
    if sid == "SandMaze":
        return {"L": SANDSTONE, "B": SANDSTONE, "G": SANDSTONE, "H": HIERO, "wall": mix(mc("sandstone"), (25, mc("cut_sandstone"))),
                "floor": pick((65, mc("smooth_sandstone")), (35, mc("cut_sandstone"))), "ceiling": mc("sandstone"),
                "lantern": mc("lantern", hanging="true", waterlogged="false"), "spike": SPIKE}
    if sid.startswith("BuriedVault"):
        return {"B": LIME(8, 10), "G": GOLD, "H": HIERO, "K": SPIKE, "wall": mc("sandstone")}
    raise KeyError(sid)


def loot_id(sid, role):
    return f"{NS}:chests/{SNAKE[sid]}_{role}"


def build(sid, variant=0):
    kinds.set_seed(variant)
    spec = SNAP[sid]
    bp = json.loads(json.dumps(spec["blueprint"]))
    kind = spec["kind"]
    opts = {"watchtower": {"pillar_rows": [(8, 10)]}, "grand_pyramid": {"shell": 3}, "ziggurat": {"shell": 3}}.get(kind, {})
    return kinds.KINDS[kind](bp, palette(sid), lambda role: loot_id(sid, role), **opts)


if __name__ == "__main__":
    for sid in SNAKE:
        S, meta = build(sid)
        print(sid, S.size, len(S.blocks), "start_height", meta["start_height"])
