#
# "@": everything is one syllable that sounds like "cat". a joke set, hard on
# purpose: it breaks the "distinct names" rule knowingly (two bats).
# no "sh" sounds, those are different; no words of more than one syllable.
#
# called: hat rat gnat bat bat walker mat vat splat cat flat brat at chat
# (cat is the kitty from the shapes set, on the same geyser as there.
#  tried and dropped: matt (a cartoon man reads as nobody in particular),
#  scat (reads as poop), stat (a bar chart reads as chart))
#

from daily.common import *

name = "@"  # in the scripts menu

dark = "#33333f"
skin = "#f5c49c"
wood = "#e0a45a"

def pupil_eye(cx, cy, r):
    return (circle(cx, cy, r, white, width=thin) + circle(cx, cy + r * 0.12, r * 0.58, eye_color, outlined=False)
            + circle(cx + r * 0.22, cy - r * 0.12, r * 0.2, white, outlined=False))

def label(text, x, y, size, fill, weight=800):
    return ('<text x="%s" y="%s" text-anchor="middle" font-family="Segoe UI" font-weight="%d" font-size="%s" fill="%s">%s</text>'
            % (x, y, weight, size, fill, text))

def hat():
    # a fedora: a pinched crown on a wide brim curling up at the sides
    felt = "#2f7bff"
    crown = "M-32,16 C-36,-10 -30,-36 -14,-40 C-6,-42 -3,-32 0,-32 C3,-32 6,-42 14,-40 C30,-36 36,-10 32,16 Z"
    return [
        path("M-60,16 C-60,2 -46,6 -34,12 L34,12 C46,6 60,2 60,16 C60,30 30,36 0,36 C-30,36 -60,30 -60,16 Z", felt),
        path(crown, felt),
        clipped(path(crown, "#000", outlined=False), rect(-40, -4, 80, 14, red, width=thin)),
        path(crown, "none"),
    ]

def rat():
    # what makes it a rat and not a mouse: a long hunched body, a long pointed
    # snout, small ears, buck teeth, and a long thick bare tail
    fur = "#8a8f9f"
    body = path("M-50,32 C-58,2 -38,-22 -8,-24 C12,-25 26,-14 34,-6 L46,20 C26,38 -38,42 -50,32 Z", fur, outlined=False)
    head = path("M14,-16 C30,-18 46,-4 62,10 C52,20 36,28 16,32 Z", fur, outlined=False)
    return [
        tube("M-46,34 C-62,42 -62,58 -42,58 C-22,58 -8,50 16,56", pink, 6),
        rect(39, 18, 8, 14, white, rx=1.5, width=thin),
        union(body, head),
        ellipse(-26, 40, 9, 5, pink), ellipse(8, 40, 9, 5, pink),
        circle(18, -16, 9, fur), circle(18, -16, 4.5, pink, outlined=False),
        circle(61, 10, 4, "#ff5f8f", width=thin),
        eye(34, 0, 4.5),
        stroke("M48,8 L62,0 M50,14 L64,16", ink, 1.6),
    ]

def gnat():
    # a small fly: big wings, red eyes
    wing = "#bdeeff"
    return [
        ellipse(-28, -14, 30, 15, wing, rotate=-30), ellipse(28, -14, 30, 15, wing, rotate=30),
        stroke("M-34,-2 L-44,-20 M34,-2 L44,-20", "#7fb8d0", 1.6),
        tube("M-8,14 L-30,26 L-36,44 M8,14 L30,26 L36,44 M-8,22 L-22,40 M8,22 L22,40", dark, 2.5),
        ellipse(0, 20, 13, 26, dark),
        circle(0, -16, 14, dark),
        circle(-9, -18, 8, red, width=thin), circle(9, -18, 8, red, width=thin),
        circle(-7, -21, 2.4, white, outlined=False), circle(11, -21, 2.4, white, outlined=False),
        tube("M-5,-28 L-12,-44 M5,-28 L12,-44", dark, 2.5),
    ]

def bat():
    # the animal: wings raised, so it fills a square rather than a thin strip
    purple = "#8a5cff"
    wing = "M10,-8 C24,-26 40,-40 60,-50 C52,-30 54,-12 60,2 C50,-4 42,2 40,12 C34,4 24,6 18,20 Z"
    mirror = re.sub(r"(-?)(\d+),", lambda m: ("" if m.group(1) else "-") + m.group(2) + ",", wing)
    ribs = "M14,-4 L58,-46 M16,2 L56,0 M16,8 L40,10"
    ribs_mirror = re.sub(r"(-?)(\d+),", lambda m: ("" if m.group(1) else "-") + m.group(2) + ",", ribs)
    return [
        union(path(wing, purple, outlined=False), path(mirror, purple, outlined=False),
              ellipse(0, 8, 24, 30, purple, outlined=False),
              poly([(-20, -8), (-16, -46), (-2, -20)], purple, outlined=False),
              poly([(20, -8), (16, -46), (2, -20)], purple, outlined=False)),
        stroke(ribs + " " + ribs_mirror, "#5f35d6", 2),
        poly([(-13, -14), (-14, -36), (-6, -20)], pink, outlined=False), poly([(13, -14), (14, -36), (6, -20)], pink, outlined=False),
        pupil_eye(-10, 0, 8), pupil_eye(10, 0, 8),
        stroke("M-6,16 Q0,20 6,16", ink, thin),
        poly([(-6, 17), (-2, 18), (-4, 24)], white, width=1.5), poly([(6, 17), (2, 18), (4, 24)], white, width=1.5),
    ]

def bat_ball():
    # the baseball bat, with a ball so it is not taken for a club or a stick
    shape = "M-58,-8 L-58,8 L-51,8 L-51,5.5 L-10,6 C10,7 28,15 46,15 A15,15 0 0 0 46,-15 C28,-15 10,-7 -10,-6 L-51,-5.5 L-51,-8 Z"
    ball = [circle(32, 36, 17, white),
            stroke("M20,26 C27,32 27,40 20,47 M44,25 C37,32 37,40 44,47", red, 2.2, extra=' stroke-dasharray="2.5 2"')]
    return ['<g transform="rotate(-40)">%s</g>' % path(shape, wood), *ball]

def mat():
    # a doormat, its word well inside the border
    red_mat = "#e63a2e"
    return [
        poly([(-50, -34), (50, -34), (60, 34), (-60, 34)], red_mat),
        poly([(-43, -27), (43, -27), (52, 27), (-52, 27)], "none", width=3),
        label("WELCOME", 0, 6, 15, gold),
    ]

def vat():
    # a sci-fi vat: wide and squat (a tall one reads as "tube" or "tank"), glass
    # between metal rims, glowing green and bubbling over. nothing floats in it:
    # anything inside gets named instead of the vat
    metal = "#8d93a8"
    goo = "#6be03a"
    window = lambda fill, outlined=True: rect(-48, -26, 96, 58, fill, outlined=outlined)
    return [
        circle(-18, -44, 9, goo), circle(8, -52, 6, goo), circle(26, -42, 5, goo),
        window("#c9f4ff"),
        clipped(window("#000", False), rect(-60, -14, 120, 60, goo, outlined=False), stroke("M-60,-14 L60,-14", "#3fae17", 3),
                circle(-26, 8, 5, white, width=1.5), circle(-8, 20, 3.5, white, width=1.5), circle(14, 0, 4, white, width=1.5),
                circle(30, 18, 5, white, width=1.5), circle(4, -6, 2.5, white, width=1.5)),
        window("none"),
        stroke("M-38,-20 L-38,24", white, 3),
        rect(-54, -34, 108, 12, metal, rx=4),
        rect(-56, 30, 112, 20, metal, rx=4),
        circle(-40, 40, 4, red, width=1.5), circle(-28, 40, 4, gold, width=1.5), circle(-16, 40, 4, green, width=1.5),
    ]

def splat():
    # paint splats in three colors, one over another, with stray drops
    def blob(cx, cy, r, color, turn, rays=()):
        # a round splat with uneven lobes around it, and streaks flung out to a
        # drop at the given angles, outlined as one shape
        lobes = [circle(cx, cy, r, color, outlined=False)]
        for angle in rays:
            a = math.radians(angle)
            ux, uy = math.cos(a), math.sin(a)
            px, py = -uy * r * 0.22, ux * r * 0.22
            lobes.append(poly([(cx + ux * r * 0.8 + px, cy + uy * r * 0.8 + py), (cx + ux * r * 0.8 - px, cy + uy * r * 0.8 - py),
                               (cx + ux * r * 1.75, cy + uy * r * 1.75)], color, outlined=False))
            lobes.append(circle(cx + ux * r * 1.8, cy + uy * r * 1.8, r * 0.17, color, outlined=False))
        for i, (size, reach) in enumerate([(0.42, 1.05), (0.3, 1.18), (0.46, 1.0), (0.26, 1.22),
                                           (0.38, 1.06), (0.32, 1.15), (0.44, 1.02), (0.28, 1.2)]):
            a = math.radians(turn + i * 45)
            lobes.append(circle(cx + r * reach * math.cos(a), cy + r * reach * math.sin(a), r * size, color, outlined=False))
        return union(*lobes)
    pink_paint, blue_paint, gold_paint = "#ff3fa4", "#2f9bff", "#ffcc00"
    return [
        blob(-14, -16, 22, pink_paint, 10, rays=(-150, -60, 200)),
        blob(22, 18, 18, blue_paint, 30, rays=(-30, 60)),
        blob(-24, 32, 11, gold_paint, 0, rays=(150,)),
        circle(30, -32, 5, gold_paint), circle(-48, 52, 3.5, blue_paint), circle(6, 50, 4, pink_paint),
    ]

def flat():
    # the music sign: a stem with a bowl on its lower right
    stem = rect(-28, -58, 15, 112, white, outlined=False)
    bowl = ('<path d="M-16,54 C14,42 40,22 38,0 C36,-20 10,-18 -16,-4 Z M-4,34 C10,26 22,14 21,4 C20,-5 8,-5 -4,4 Z" '
            'fill="%s" fill-rule="evenodd"/>' % white)
    return [union(stem, bowl)]

def brat():
    # a kid pulling a face: one eye squeezed shut, tongue out
    hair = "#ff8a1f"
    return [
        circle(-44, 6, 9, skin), circle(44, 6, 9, skin),
        circle(0, 6, 44, skin),
        path("M-42,-6 C-46,-40 -12,-54 0,-50 L8,-62 L12,-48 L26,-56 L24,-42 C40,-34 46,-20 42,-6 "
             "C30,-22 10,-26 -6,-22 C-20,-20 -34,-16 -42,-6 Z", hair),
        stroke("M-24,4 L-14,8 L-24,12", ink, 3.5),
        eye(16, 7, 6),
        path("M-16,26 Q0,32 16,26 Q12,34 0,34 Q-12,34 -16,26 Z", "#5a1a1a", width=thin),
        path("M-9,30 L9,30 C10,46 -10,46 -9,30 Z", "#ff4f7b", width=thin),
        stroke("M0,32 L0,40", "#c02a50", 1.5),
        circle(-30, 22, 5, pink, outlined=False), circle(30, 22, 5, pink, outlined=False),
    ]

def at():
    # white like the numbers set: the most contrast over any floor (gold was weakest)
    return ['<text x="0" y="0" text-anchor="middle" font-family="Segoe UI" font-weight="700" font-size="120" '
            'fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round" paint-order="stroke">@</text>'
            % (white, ink, 2 * line + 2)]

def chat():
    # a speech bubble
    return [
        union(rect(-56, -42, 112, 72, white, rx=22, outlined=False), poly([(-30, 20), (-8, 26), (-40, 50)], white, outlined=False)),
        circle(-24, -6, 8, dark, outlined=False), circle(0, -6, 8, dark, outlined=False), circle(24, -6, 8, dark, outlined=False),
    ]

icons = [hat, rat, gnat, bat, bat_ball, handmade("walker"), mat, vat, splat, "Data/icons/kitty.png", flat, brat, at, chat]
