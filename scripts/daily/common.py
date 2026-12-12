#
# shared drawing helpers and palette for the daily geyser icon sets.
#
# what a set is for: people call out geysers by icon, quickly and under stress.
# - every icon must be clearly visible in the world and instantly recognizable:
#   simple, outlined, bright and/or colorful, the same size as the others.
# - what matters is what people will call it on sight, not what we name it:
#   that word must be one non-native english speakers know, short, and
#   distinct from what they will call the others in the set (beware shared
#   starts like snowman/snowflake, near-homophones like bell/ball). name the
#   drawing function after that word.
# - some sets break these on purpose, for fun; say so at the top of the set.
#
# the style follows Data/icons (frog, fish, fox): every part outlined in near
# black, flat fills in strong saturated colors, dark eyes with a white glint, and
# the subject filling the whole canvas, so the icons match those in size and
# stay readable over any floor. no two-tone shading (a darker area on one side):
# it was tried, and from afar it only muddies the color. a subject with thin or
# long parts (wings, a long face, big ears) comes out small once fitted to the
# canvas: keep the main mass chunky.
#
# icons are drawn in a -64..64 box centered on 0,0 and rendered at 512px like
# Data/icons. outlines are centered on the shape edge, so keep shapes within
# about +-60 for the outline to fit. size and position need not be exact:
# daily_icons.py renders each icon once, measures it, and renders it again
# centered and scaled to fill_target, so every set comes out the same size.
#

import base64
import itertools
import math
import re
import struct
import subprocess
import tempfile
import zlib
from pathlib import Path

size = 512
edge = Path("C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe")

ink = "#161616"
line = 4.0  # outline width in the 128 box: ~3% of the icon, as in Data/icons
thin = 2.5  # for small details, where a full outline would swallow the fill

white = "#ffffff"
red = "#ff3340"
gold = "#ffcc00"
green = "#22c94a"
blue = "#1f86ff"
pink = "#ff8fb4"  # cheeks, inner ears, noses
eye_color = "#2a2a35"

def pts(points):
    return " ".join("%.2f,%.2f" % p for p in points)

def paint(fill, outlined=True, width=None):
    text = 'fill="%s"' % fill
    if outlined:
        text += ' stroke="%s" stroke-width="%s" stroke-linejoin="round"' % (ink, width or line)
    return text

def poly(points, fill, outlined=True, width=None):
    return '<polygon points="%s" %s/>' % (pts(points), paint(fill, outlined, width))

def circle(cx, cy, r, fill, outlined=True, width=None):
    return '<circle cx="%s" cy="%s" r="%s" %s/>' % (cx, cy, r, paint(fill, outlined, width))

def ellipse(cx, cy, rx, ry, fill, rotate=0, outlined=True, width=None):
    t = ' transform="rotate(%s %s %s)"' % (rotate, cx, cy) if rotate else ""
    return '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" %s%s/>' % (cx, cy, rx, ry, paint(fill, outlined, width), t)

def rect(x, y, w, h, fill, rx=0, transform="", outlined=True, width=None):
    t = ' transform="%s"' % transform if transform else ""
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" %s%s/>' % (x, y, w, h, rx, paint(fill, outlined, width), t)

def path(d, fill, outlined=True, width=None):
    return '<path d="%s" %s/>' % (d, paint(fill, outlined, width))

def stroke(d, color, width, cap="round", extra=""):
    # a plain line: icing, veins, detail strokes
    return ('<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="%s" stroke-linejoin="round"%s/>'
            % (d, color, width, cap, extra))

def tube(d, color, width, cap="round", extra=""):
    # a thick line with an outline: an ink line under the colored one
    return stroke(d, ink, width + 2 * line, cap) + stroke(d, color, width, cap, extra)

def union(*elements):
    # several unoutlined shapes outlined as one silhouette: ink copies grown by
    # the outline width first, then the fills on top, so no lines where they overlap
    grown = 'fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"' % (ink, ink, 2 * line)
    under = [re.sub(r'fill="[^"]*"', grown, element, count=1) for element in elements]
    return "".join(under + list(elements))

_clip_ids = itertools.count(1)

def clipped(clip_element, *inner):
    # `inner` drawn only inside `clip_element` (its fill is ignored)
    clip_id = "clip%d" % next(_clip_ids)
    return '<clipPath id="%s">%s</clipPath><g clip-path="url(#%s)">%s</g>' % (clip_id, clip_element, clip_id, "".join(inner))

def eye(cx, cy, r):
    # dark eye with a white glint, as in Data/icons
    return circle(cx, cy, r, eye_color, width=thin) + circle(cx + r * 0.3, cy - r * 0.35, r * 0.35, white, outlined=False)

repo = Path(__file__).resolve().parent.parent.parent

def image(png, x=-64, y=-64, width=128, height=None, crop=None):
    # an existing png from the repo, such as "Data/numbers/4.png", drawn into the
    # box at x, y (by default the whole 128 box). crop=(left, top, width, height)
    # in the png's pixels draws just that part. embedded, so the svg stands alone.
    # a drawing made of it is measured and fitted like any other, which rescales
    # images whose subject only fills part of their canvas
    href = "data:image/png;base64," + base64.b64encode((repo / png).read_bytes()).decode()
    if crop is None:
        height = height or width
        return '<image href="%s" x="%s" y="%s" width="%s" height="%s"/>' % (href, x, y, width, height)
    left, top, crop_width, crop_height = crop
    height = height or width * crop_height / crop_width
    size = struct.unpack(">II", (repo / png).read_bytes()[16:24])
    return ('<svg x="%s" y="%s" width="%s" height="%s" viewBox="%s %s %s %s" preserveAspectRatio="none">'
            '<image href="%s" width="%s" height="%s"/></svg>'
            % (x, y, width, height, left, top, crop_width, crop_height, href, size[0], size[1]))

class handmade:
    # an entry in a set's `icons` for an image saved straight to
    # Data/daily/<set>/<n>.png, its only copy: daily_icons.py keeps that file as
    # it is (no drawing, fitting or shrinking) when it rebuilds the set. the
    # primary way to make a set: drawing functions are only for icons that have
    # no image to start from. shrink the image with pngshrink.py before adding it.
    # name it after what people will call it, like a drawing function
    def __init__(self, name):
        self.__name__ = name

def starburst(cx, cy, radii, inner, rotation=0):
    points = []
    n = len(radii)
    for i, r in enumerate(radii):
        for a, rr in ((i / n, r), ((i + 0.5) / n, inner)):
            angle = math.radians(rotation + a * 360)
            points.append((cx + math.sin(angle) * rr, cy - math.cos(angle) * rr))
    return points

def rotated(points, degrees):
    a = math.radians(degrees)
    return [(x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)) for x, y in points]

def make_svg(parts, transform=""):
    body = "".join(parts)
    if transform:
        body = '<g transform="%s">%s</g>' % (transform, body)
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="{s}" height="{s}" viewBox="-64 -64 128 128">{p}</svg>'
            ).format(s=size, p=body)

# every icon is scaled to span this much of the canvas on its longer side, close
# to Data/icons' animals (~1.0; kitty is 0.83), so all sets match in size
fill_target = 0.97

def opaque_bounds(png_path: Path):
    # (left, top, right, bottom) of the visible pixels in a rendered icon, in the
    # 128 box. a small png reader: edge writes 8-bit rgba, and no image library
    # is installed here
    data = png_path.read_bytes()
    width, height = struct.unpack(">II", data[16:24])
    assert data[24] == 8 and data[25] == 6, "expected 8-bit rgba"
    chunks, pos = b"", 8
    while pos < len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        if data[pos + 4:pos + 8] == b"IDAT":
            chunks += data[pos + 8:pos + 8 + length]
        pos += 12 + length
    raw = zlib.decompress(chunks)
    stride = width * 4
    previous = bytearray(stride)
    left, top, right, bottom = width, height, -1, -1
    offset = 0
    for y in range(height):
        kind = raw[offset]
        row = bytearray(raw[offset + 1:offset + 1 + stride])
        offset += 1 + stride
        for x in range(stride):
            a = row[x - 4] if x >= 4 else 0
            b = previous[x]
            c = previous[x - 4] if x >= 4 else 0
            if kind == 1:
                row[x] = (row[x] + a) & 255
            elif kind == 2:
                row[x] = (row[x] + b) & 255
            elif kind == 3:
                row[x] = (row[x] + ((a + b) >> 1)) & 255
            elif kind == 4:
                pa, pb, pc = abs(b - c), abs(a - c), abs(a + b - 2 * c)
                row[x] = (row[x] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        alphas = row[3::4]
        visible = [x for x in range(width) if alphas[x] > 60]
        if visible:
            left, right = min(left, visible[0]), max(right, visible[-1] + 1)
            top, bottom = min(top, y), y + 1
        previous = row
    unit = 128 / width
    return (left * unit - 64, top * unit - 64, right * unit - 64, bottom * unit - 64)

# for text-like sets (a drawing function with fit = "height"), every icon gets
# the same height instead, so letters keep one size; one too wide for the
# canvas is narrowed to fit rather than shrunk
fit_height = 0.7

def fit_transform(bounds, mode="longest", height=None):
    # centers the icon and scales it: its longer side to fill_target of the
    # canvas, or with mode "height" its height to `height` (default fit_height),
    # for a set whose icons are long rows of letters
    left, top, right, bottom = bounds
    cx, cy = (left + right) / 2, (top + bottom) / 2
    if mode == "height":
        scale_y = (height or fit_height) * 128 / (bottom - top)
        scale_x = min(scale_y, fill_target * 128 / (right - left))
    else:
        scale_x = scale_y = fill_target * 128 / max(right - left, bottom - top)
    return "translate(%.3f %.3f) scale(%.4f %.4f)" % (-cx * scale_x, -cy * scale_y, scale_x, scale_y)

def render(svg_path: Path, png_path: Path, px=size):
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run([str(edge), "--headless", "--disable-gpu", "--hide-scrollbars",
                        "--user-data-dir=" + profile, "--force-device-scale-factor=1",
                        "--default-background-color=00000000", "--window-size=%d,%d" % (px, px),
                        "--screenshot=" + str(png_path), svg_path.as_uri()],
                       check=True, capture_output=True)
