#
# animals: the shapes set's frog, fish, fox and kitty, reused as they are and on
# the same geysers as there, plus animal faces drawn to match them.
#
# called: pig bee owl dog panda crab bunny monkey zebra kitty fox goat frog fish
# (sheep and cow are drawn too, as spares: sheep is too close to goat, cow to panda and zebra)
#

from daily.common import *

dark = "#33333f"  # black fur and stripes, lighter than the outline so it still shows

def pupil_eye(cx, cy, r):
    # white eye with a dark pupil, for dark patches and faces where eye() would not show
    return (circle(cx, cy, r, white, width=thin) + circle(cx, cy + r * 0.12, r * 0.58, eye_color, outlined=False)
            + circle(cx + r * 0.22, cy - r * 0.12, r * 0.2, white, outlined=False))

def cheeks(x, y, r=5):
    return circle(-x, y, r, pink, outlined=False) + circle(x, y, r, pink, outlined=False)

def pig():
    skin = "#ff9ec2"
    snout = "#ff74a6"
    return [
        poly([(-44, -14), (-40, -52), (-14, -32)], skin), poly([(44, -14), (40, -52), (14, -32)], skin),
        poly([(-38, -22), (-36, -42), (-22, -31)], snout, outlined=False),
        poly([(38, -22), (36, -42), (22, -31)], snout, outlined=False),
        ellipse(0, 8, 48, 42, skin),
        ellipse(0, 22, 20, 14, snout),
        ellipse(-7, 22, 3.5, 5, "#b8205a", outlined=False), ellipse(7, 22, 3.5, 5, "#b8205a", outlined=False),
        eye(-18, -2, 6), eye(18, -2, 6),
        cheeks(31, 14, 5),
    ]

def bee():
    # a big round body so it fills the box like the others; bright antennae
    body = lambda fill, outlined: ellipse(0, 8, 46, 46, fill, outlined=outlined)
    return [
        ellipse(-26, -34, 16, 11, "#bdeeff", rotate=-30), ellipse(26, -34, 16, 11, "#bdeeff", rotate=30),
        tube("M-10,-36 C-12,-48 -18,-54 -24,-58 M10,-36 C12,-48 18,-54 24,-58", gold, 4),
        circle(-24, -58, 6, gold), circle(24, -58, 6, gold),
        poly([(-9, 48), (9, 48), (0, 62)], dark),
        body(gold, False),
        clipped(body("#000", False), rect(-60, 18, 120, 12, dark, outlined=False), rect(-60, 40, 120, 12, dark, outlined=False)),
        body("none", True),
        eye(-15, -10, 7), eye(15, -10, 7),
        stroke("M-7,3 Q0,9 7,3", ink, thin),
        cheeks(28, 2, 5),
    ]

def owl():
    purple = "#9466ff"
    body = lambda fill, outlined: path("M-42,-30 L-30,-56 L-14,-40 L14,-40 L30,-56 L42,-30 C52,0 46,44 0,50 C-46,44 -52,0 -42,-30 Z",
                                       fill, outlined)
    return [
        ellipse(-12, 52, 8, 5, "#ff9500"), ellipse(12, 52, 8, 5, "#ff9500"),
        body(purple, False),
        clipped(body("#000", False), ellipse(0, 36, 24, 18, "#e8dcff")),
        body("none", True),
        circle(-19, -12, 20, white), circle(19, -12, 20, white),
        circle(-19, -12, 12, gold, width=thin), circle(19, -12, 12, gold, width=thin),
        circle(-19, -12, 7, eye_color, outlined=False), circle(19, -12, 7, eye_color, outlined=False),
        circle(-16, -15, 2.5, white, outlined=False), circle(22, -15, 2.5, white, outlined=False),
        poly([(-7, 6), (7, 6), (0, 19)], "#ff9500", width=thin),
    ]

def dog():
    fur = "#f2a540"
    ear = "#8a4a1c"
    return [
        ellipse(-38, 2, 14, 30, ear, rotate=18), ellipse(38, 2, 14, 30, ear, rotate=-18),
        ellipse(0, 4, 40, 42, fur),
        ellipse(0, 25, 22, 16, "#fff1dc"),
        ellipse(0, 13, 10, 7, eye_color, width=thin),
        circle(-3, 11, 2.2, white, outlined=False),
        stroke("M0,20 L0,26 M-8,26 Q-4,31 0,26 Q4,31 8,26", ink, thin),
        eye(-15, -8, 6.5), eye(15, -8, 6.5),
    ]

def panda():
    return [
        circle(-36, -28, 14, dark), circle(36, -28, 14, dark),
        ellipse(0, 8, 48, 42, white),
        ellipse(-19, 2, 11, 14, dark, rotate=30, width=thin), ellipse(19, 2, 11, 14, dark, rotate=-30, width=thin),
        pupil_eye(-18, 0, 5.5), pupil_eye(18, 0, 5.5),
        ellipse(0, 18, 8, 5.5, dark, width=thin),
        stroke("M0,23 L0,27 M-7,27 Q0,33 7,27", ink, thin),
        cheeks(32, 22, 5),
    ]

def crab():
    shell = red
    leg = "M-30,20 L-50,14 M-32,28 L-52,30 M-28,36 L-46,46 M30,20 L50,14 M32,28 L52,30 M28,36 L46,46"
    def claw(cx, cy, tilt):
        # a pincer: a disc with a notch, opening away from the body
        r = 16
        a1, a2 = math.radians(-90 + tilt + 28), math.radians(-90 + tilt - 28)
        d = "M%.2f,%.2f L%.2f,%.2f A%d,%d 0 1 1 %.2f,%.2f Z" % (
            cx, cy, cx + r * math.cos(a1), cy + r * math.sin(a1), r, r, cx + r * math.cos(a2), cy + r * math.sin(a2))
        return path(d, shell)
    return [
        tube(leg, shell, 6),
        tube("M-26,10 L-38,-18 M26,10 L38,-18", shell, 8),
        claw(-38, -28, -20), claw(38, -28, 20),
        tube("M-12,4 L-13,-16 M12,4 L13,-16", shell, 7),
        ellipse(0, 22, 38, 26, shell),
        pupil_eye(-13, -22, 11), pupil_eye(13, -22, 11),
        stroke("M-10,28 Q0,35 10,28", ink, thin),
        cheeks(22, 24, 4.5),
    ]

def bunny():
    return [
        ellipse(-17, -26, 12, 32, white, rotate=-8), ellipse(17, -26, 12, 32, white, rotate=8),
        ellipse(-17, -24, 5.5, 22, pink, rotate=-8, outlined=False),
        ellipse(17, -24, 5.5, 22, pink, rotate=8, outlined=False),
        ellipse(0, 18, 40, 36, white),
        eye(-14, 12, 6), eye(14, 12, 6),
        path("M-5,24 L5,24 L0,30 Z", "#ff5f8f", width=thin),
        stroke("M0,30 L0,34 M-7,36 Q-3,39 0,34 Q3,39 7,36", ink, thin),
        stroke("M-12,28 L-28,24 M-12,32 L-28,34 M12,28 L28,24 M12,32 L28,34", "#8a94aa", 1.8),
        cheeks(26, 32, 4.5),
    ]

def monkey():
    # a big head, ears tucked close, so it does not come out small
    fur = "#a85a22"
    face = "#ffc68a"
    return [
        circle(-41, 6, 12, fur), circle(41, 6, 12, fur),
        circle(-41, 6, 6, face, outlined=False), circle(41, 6, 6, face, outlined=False),
        circle(0, 4, 44, fur),
        union(circle(-14, -2, 15, face, outlined=False), circle(14, -2, 15, face, outlined=False),
              ellipse(0, 22, 28, 18, face, outlined=False)),
        eye(-13, -2, 6), eye(13, -2, 6),
        circle(-4, 15, 2.2, eye_color, outlined=False), circle(4, 15, 2.2, eye_color, outlined=False),
        stroke("M-12,25 Q0,35 12,25", ink, thin),
        tube("M-4,-38 C-6,-50 6,-54 8,-46", fur, 4),
    ]

def zebra():
    # a wide, smiling face; the grey snout is part of the head, not stuck on
    head = lambda fill, outlined: path("M0,-44 C28,-44 38,-22 38,0 C38,26 26,46 0,46 C-26,46 -38,26 -38,0 "
                                       "C-38,-22 -28,-44 0,-44 Z", fill, outlined)
    # wedges coming in from the edges, kept clear of the eyes so they do not read as heavy lids
    wedges = [[(-42, y - 8), (tip, y), (-42, y + 8)] for y, tip in ((-30, -18), (-8, -30), (14, -18))]
    stripes = "".join(poly(w, dark, outlined=False) + poly([(-x, y) for x, y in w], dark, outlined=False) for w in wedges)
    stripes += stroke("M-9,-46 Q-6,-36 0,-35 Q6,-36 9,-46", dark, 6)
    return [
        poly([(-20, -34), (-32, -58), (-6, -42)], white), poly([(20, -34), (32, -58), (6, -42)], white),
        poly([(-27, -48), (-32, -58), (-21, -53)], dark, outlined=False), poly([(27, -48), (32, -58), (21, -53)], dark, outlined=False),
        path("M-10,-42 L-6,-56 L-2,-46 L2,-58 L6,-46 L10,-56 L12,-40 Z", dark),
        head(white, False),
        clipped(head("#000", False), stripes, ellipse(0, 38, 40, 24, "#8f93b0")),
        head("none", True),
        ellipse(-9, 28, 3.5, 4.5, dark, outlined=False), ellipse(9, 28, 3.5, 4.5, dark, outlined=False),
        stroke("M-9,36 Q0,42 9,36", ink, thin),
        eye(-14, -8, 6.5), eye(14, -8, 6.5),
    ]

def goat():
    # a wide face, light horns that show on dark floors, a beard
    coat = "#a3b0d0"
    head = lambda fill, outlined: path("M0,-40 C26,-40 34,-20 34,2 C34,26 22,42 0,44 C-22,42 -34,26 -34,2 "
                                       "C-34,-20 -26,-40 0,-40 Z", fill, outlined)
    return [
        tube("M-12,-34 C-16,-52 -30,-58 -42,-52 M12,-34 C16,-52 30,-58 42,-52", "#f2dcae", 9),
        ellipse(-42, -10, 18, 8, coat, rotate=18), ellipse(42, -10, 18, 8, coat, rotate=-18),
        ellipse(-42, -9, 11, 3.5, pink, rotate=18, outlined=False), ellipse(42, -9, 11, 3.5, pink, rotate=-18, outlined=False),
        path("M-11,38 L11,38 L4,58 L0,52 L-4,58 Z", "#6f7da3"),
        head(coat, False),
        clipped(head("#000", False), ellipse(0, 38, 36, 20, "#e9edf7")),
        head("none", True),
        ellipse(-7, 30, 3, 4, "#5b6380", outlined=False), ellipse(7, 30, 3, 4, "#5b6380", outlined=False),
        stroke("M-7,37 Q0,41 7,37", ink, thin),
        eye(-13, -6, 6.5), eye(13, -6, 6.5),
        cheeks(24, 10, 4.5),
    ]

def sheep():
    wool = "#fbf6ea"
    face_color = "#5e5866"
    puffs = [(-30, -26), (-10, -36), (12, -36), (32, -26), (42, -6), (40, 16), (26, 32), (-26, 32), (-40, 16), (-42, -6)]
    fluff = union(*[circle(x, y, 18, wool, outlined=False) for x, y in puffs])
    return [
        ellipse(-44, -2, 15, 8, face_color, rotate=-20), ellipse(44, -2, 15, 8, face_color, rotate=20),
        fluff,
        circle(0, 0, 34, wool, outlined=False),
        ellipse(0, 10, 24, 30, face_color),
        union(circle(-12, -18, 11, wool, outlined=False), circle(0, -22, 11, wool, outlined=False),
              circle(12, -18, 11, wool, outlined=False)),
        pupil_eye(-10, 6, 6), pupil_eye(10, 6, 6),
        ellipse(0, 24, 6, 4, pink, width=thin),
        stroke("M0,28 L0,31 M-5,32 Q0,36 5,32", ink, thin),
    ]

def cow():
    head = lambda fill, outlined: ellipse(0, 0, 38, 40, fill, outlined=outlined)
    return [
        tube("M-24,-30 C-34,-36 -38,-46 -34,-54 M24,-30 C34,-36 38,-46 34,-54", "#f5e6c6", 7),
        ellipse(-44, -14, 16, 8, white, rotate=-20), ellipse(44, -14, 16, 8, white, rotate=20),
        ellipse(-44, -14, 9, 4, pink, rotate=-20, outlined=False), ellipse(44, -14, 9, 4, pink, rotate=20, outlined=False),
        head(white, False),
        clipped(head("#000", False), ellipse(-24, -20, 18, 22, dark, outlined=False), ellipse(26, 4, 14, 18, dark, outlined=False)),
        head("none", True),
        ellipse(0, 28, 32, 20, pink),
        ellipse(-11, 28, 4, 6, "#b8205a", outlined=False), ellipse(11, 28, 4, 6, "#b8205a", outlined=False),
        eye(-15, -6, 6), pupil_eye(16, -4, 6.5),
    ]

icons = [pig, bee, owl, dog, panda, crab, bunny, monkey, zebra, "Data/icons/kitty.png", "Data/icons/fox.png",
         goat, "Data/icons/frog.png", "Data/icons/fish.png"]
