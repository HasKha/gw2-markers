#
# ura toxic geyser "daily" markers: sets of 14 icons, cycled one set a day.
#
# w8.xml has 14 markers (same order as the numbers set) showing Data/daily/1/<n>.png;
# pack.lua points them at Data/daily/<set>/<n>.png, moving on to the next set at
# every daily reset and wrapping around after the last. adding or reordering sets
# only changes the images and pack.lua's list of sets, never w8.xml.
#
#   python scripts/daily_icons.py                       every set
#   python scripts/daily_icons.py --set roman           one set
#   python scripts/daily_icons.py --set roman --set animals
#
# Data is the data: the images in Data/daily/<set>/<n>.png are what a set is,
# and the primary way to make a set is to put its 14 images there directly
# (shrunk with pngshrink.py first, to keep the zip small). no copy of them
# belongs anywhere else, such as under scripts. drawing icons with a script is
# only for what has no image to start from (as most of the early sets did).
#
# each set lives in scripts/daily/<theme>.py as an `icons` list of 14 entries:
# - handmade("name"), the default: the image in Data/daily/<set>/<n>.png, its
#   only copy, kept exactly as it is (see unaware.py, a set of only these)
# - a path (from the repo root) of an existing image to reuse as it is, such as
#   "Data/icons/frog.png", copied in and shrunk
# - a drawing function, only as needed: drawn as svg, rendered with headless
#   edge, fitted to the size of the others and shrunk
# and optionally a `name` for the scripts menu, when it differs from the
# module's (such as "@"). `sets` below is the cycle order: a set's folder is its
# place in `sets`. rebuilds the sets into Data/daily/1..N, keeping handmade
# images, writes svgs and a contact sheet per set to tmp/daily (scratch,
# gitignored), and updates the daily_sets list in pack.lua.
#
# to turn an image that is not icon-shaped yet (another size or aspect ratio,
# empty margins) into a handmade one, draw it once with image() from
# daily/common.py so it is fitted like the rest, then switch the entry to
# handmade and delete the source.
#

import argparse
import importlib
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from daily.common import edge, fit_transform, handmade, make_svg, opaque_bounds, render
from pngshrink import shrink

root = Path(__file__).resolve().parent.parent
svg_folder = root / "tmp/daily"
png_folder = root / "Data/daily"
pack_script = root / "pack.lua"
count = 14

# cycle order: set 1 is also what overlays without scripting show.
sets = [
    "wintersday",
    "animals",
    "roman",
    "binary",
    "hex",
    "rhymes",
    "unaware",
]

def contact_sheet(number, theme, names):
    # all 14 icons on a floor-ish background, to eyeball a set at a glance
    cells = "".join('<div><img src="%s" width="128"><br>%d %s</div>'
                    % ((png_folder / str(number) / ("%d.png" % n)).as_uri(), n, name)
                    for n, name in enumerate(names, 1))
    html = ('<html><body style="margin:0;background:#3b4a2a;color:#fff;font:13px sans-serif">'
            '<div style="padding:4px">set %d: %s</div>'
            '<div style="display:grid;grid-template-columns:repeat(7,148px);text-align:center">%s</div>'
            '</body></html>' % (number, theme, cells))
    html_path = svg_folder / ("%d_sheet.html" % number)
    html_path.write_text(html)
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run([str(edge), "--headless", "--disable-gpu", "--hide-scrollbars",
                        "--user-data-dir=" + profile, "--force-device-scale-factor=1",
                        "--allow-file-access-from-files", "--window-size=1036,340",
                        "--screenshot=" + str(svg_folder / ("%d_sheet.png" % number)), html_path.as_uri()],
                       check=True, capture_output=True)

def display_name(theme):
    # what the scripts menu calls a set: its module's `name`, if it has one (a
    # name python cannot import, such as "@"), else the module's own name
    return getattr(importlib.import_module("daily." + theme), "name", theme)

def main():
    parser = argparse.ArgumentParser(description="Render the daily geyser icon sets.")
    parser.add_argument("--set", action="append", choices=sets, dest="only",
                        help="render only this set (repeat for several); default: every set")
    only = parser.parse_args().only

    # folders past the last set, from sets since removed, would still ship in the zip
    for folder in png_folder.glob("*"):
        if folder.is_dir() and not (folder.name.isdigit() and 1 <= int(folder.name) <= len(sets)):
            shutil.rmtree(folder)
    for number, theme in enumerate(sets, 1):
        if only and theme not in only:
            continue
        icons = importlib.import_module("daily." + theme).icons
        assert len(icons) == count, "%s needs exactly %d icons, has %d" % (theme, count, len(icons))
        # a set's folder is rebuilt, so no image from an older version lingers;
        # only handmade images, which exist nowhere else, are kept
        kept = {"%d.png" % n for n, draw in enumerate(icons, 1) if isinstance(draw, handmade)}
        for old in (png_folder / str(number)).glob("*"):
            if old.is_dir():
                shutil.rmtree(old)
            elif old.name not in kept:
                old.unlink()
        (svg_folder / str(number)).mkdir(parents=True, exist_ok=True)
        (png_folder / str(number)).mkdir(parents=True, exist_ok=True)
        for n, draw in enumerate(icons, 1):
            png_path = png_folder / str(number) / ("%d.png" % n)
            if isinstance(draw, handmade):
                assert png_path.exists(), "%s icon %d (%s) is handmade, but %s is missing" % (theme, n, draw.__name__, png_path)
                continue
            if isinstance(draw, str):
                shutil.copyfile(root / draw, png_path)
                continue
            # drawn at half size (so nothing spills off the canvas) and measured, then
            # drawn again centered and scaled to fill_target
            parts = draw()
            svg_path = svg_folder / str(number) / ("%d_%s.svg" % (n, draw.__name__))
            svg_path.write_text(make_svg(parts, "scale(0.5)"))
            render(svg_path, png_path)
            bounds = [edge * 2 for edge in opaque_bounds(png_path)]
            svg_path.write_text(make_svg(parts, fit_transform(bounds, getattr(draw, "fit", "longest"), getattr(draw, "fit_height", None))))
            render(svg_path, png_path)
        # palette pngs, a third of the size, so each new set adds little to the zip
        for png_path in (png_folder / str(number)).glob("*.png"):
            if png_path.name not in kept:
                shrink(png_path)
        contact_sheet(number, display_name(theme), [Path(draw).stem if isinstance(draw, str) else draw.__name__ for draw in icons])
        print("wrote %s (%s), sheet in %s" % (png_folder / str(number), theme, svg_folder / ("%d_sheet.png" % number)))

    text = pack_script.read_text()
    names = ", ".join('"%s"' % display_name(theme) for theme in sets)
    updated, found = re.subn(r"local daily_sets = \{[^}]*\}", "local daily_sets = { %s }" % names, text)
    assert found == 1, "daily_sets not found in pack.lua"
    if updated != text:
        pack_script.write_text(updated)
    print("pack.lua cycles %d set%s: %s" % (len(sets), "" if len(sets) == 1 else "s", names))

if __name__ == "__main__":
    main()
