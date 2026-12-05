#!/usr/bin/env python3
"""Read the translated structure templates back from data/khemet/structure/*.nbt, check them and draw them (see shadwlib/translate.py).

    PYTHONPATH=<pylibs> py -3.10 tools/check_structures.py [--ascii] [--png]
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import from_blueprint as fb  # noqa: E402
from shadwlib import translate  # noqa: E402

COLORS = {"white_limestone": (232, 226, 206), "weathered_pyramid_stone": (200, 188, 160), "cracked_temple_stone": (190, 178, 150), "golden_sandstone": (226, 184, 80),
          "hieroglyph_bricks": (176, 150, 100), "hieroglyph_stone": (170, 144, 96), "gold_inlaid_tile": (212, 170, 70), "polished_pharaoh_stone": (214, 196, 150),
          "painted_temple_wall": (196, 120, 80), "jungle_planks": (160, 115, 80), "packed_mud": (140, 106, 80), "mud_bricks": (137, 103, 79)}

if __name__ == "__main__":
    sys.exit(translate.check(fb, HERE.parent, sys.argv[1:], COLORS))
