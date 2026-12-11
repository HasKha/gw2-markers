#
# wintersday: Tyria's winter holiday. the bell, snowman, gift, cup, candy,
# snowflake, glove, hat and sweater follow the shapes and colors of their
# in-game wintersday icons (bell, freezie, gift, eggnog, candy cane, snowflake,
# mittens, hood, sweater), redrawn flat and outlined.
#
# called: tree gift bell snowman snowflake candy glove hat sweater cup cookie sock deer house
#

from daily.common import *

def tree():
    tiers = [[(-52, 42), (0, -4), (52, 42)], [(-42, 16), (0, -28), (42, 16)], [(-31, -8), (0, -46), (31, -8)]]
    parts = [rect(-10, 36, 20, 20, "#a8642e")]
    for points in tiers:
        parts.append(shaded(lambda fill, outlined, points=points: poly(points, fill, outlined), green,
                            rect(4, -64, 64, 128, green_shade, outlined=False)))
    for x, y, color in ((-26, 34, red), (24, 35, blue), (10, 8, gold), (-14, 6, blue), (-4, -20, red), (12, -16, gold)):
        parts.append(circle(x, y, 5.5, color, width=thin))
    parts.append(poly(starburst(0, -47, [14] * 5, 6), gold))
    return parts

def gift():
    # in-game: a gold box tied with a red ribbon and bow
    box = "#f5c842"
    box_shade = "#d9a52a"
    body = lambda fill, outlined: rect(-44, -8, 88, 60, fill, 4, outlined=outlined)
    lid = lambda fill, outlined: rect(-52, -26, 104, 22, fill, 4, outlined=outlined)
    return [
        ellipse(-20, -40, 20, 12, red, rotate=-22),
        ellipse(20, -40, 20, 12, red, rotate=22),
        body(box, False),
        clipped(body("#000", False), rect(14, -10, 40, 70, box_shade, outlined=False), rect(-60, 14, 120, 14, red)),
        body("none", True),
        shaded(lid, box, rect(20, -30, 40, 30, box_shade, outlined=False)),
        rect(-8, -26, 16, 78, red),
        path("M-6,-32 L-18,-12 L-10,-12 Z M6,-32 L18,-12 L10,-12 Z", red_shade, width=thin),
        circle(0, -35, 8, red_shade),
    ]

def bell():
    # in-game: a bronze hand bell, tilted, its clapper showing
    bronze = "#e3a33f"
    bronze_shade = "#bf7d26"
    body = lambda fill, outlined: path("M0,-40 C-22,-40 -28,-24 -28,-2 L-28,14 C-28,26 -46,30 -48,40 L48,40 "
                                       "C46,30 28,26 28,14 L28,-2 C28,-24 22,-40 0,-40 Z", fill, outlined)
    return [
        '<g transform="rotate(28)">',
        rect(-7, -56, 14, 20, bronze_shade, 3),
        circle(0, -58, 9, bronze),
        circle(0, 46, 9, "#3fb8b0"),
        ellipse(0, 40, 48, 10, "#6b4220"),
        body(bronze, False),
        clipped(body("#000", False),
                path("M10,-46 C22,-28 20,10 24,44 L60,44 L60,-60 Z", bronze_shade, outlined=False),
                ellipse(-14, -14, 5, 18, "#f8d48a", outlined=False),
                stroke("M-34,6 Q0,14 34,6 M-36,18 Q0,26 36,18", ink, thin)),
        body("none", True),
        '</g>',
    ]

def snowman():
    # in-game freezie: a red top hat with a black band, coal eyes and smile, carrot nose
    head = lambda fill, outlined: circle(0, 12, 46, fill, outlined=outlined)
    hat = lambda fill, outlined: rect(-26, -58, 52, 24, fill, 4, outlined=outlined)
    brim = lambda fill, outlined: rect(-40, -38, 80, 10, fill, 5, outlined=outlined)
    return [
        shaded(head, white, circle(0, 12, 46, snow_shade, outlined=False), circle(-8, 4, 45, white, outlined=False)),
        shaded(hat, red, rect(8, -64, 30, 40, red_shade, outlined=False)),
        rect(-26, -44, 52, 8, "#2e2e38", width=thin),
        shaded(brim, red, rect(14, -40, 40, 14, red_shade, outlined=False)),
        circle(-28, 29, 6, "#ffb8c6", outlined=False), circle(28, 31, 6, "#ffb8c6", outlined=False),
        eye(-15, 6, 6), eye(15, 6, 6),
        poly([(-2, 14), (27, 20), (-2, 25)], "#ff8a1f"),
        "".join(circle(x, y, 2.8, eye_color, outlined=False) for x, y in ((-16, 35), (-8, 39), (0, 40), (8, 39), (16, 35))),
    ]

def snowflake():
    # in-game: an icy blue and white flake
    arm = [((0, 0), (0, -52)), ((0, -32), (-14, -45)), ((0, -32), (14, -45)),
           ((0, -14), (-10, -25)), ((0, -14), (10, -25))]
    d = ""
    for angle in range(0, 360, 60):
        for segment in arm:
            (x1, y1), (x2, y2) = rotated(list(segment), angle)
            d += "M%.2f,%.2f L%.2f,%.2f " % (x1, y1, x2, y2)
    hexagon = [rotated([(0, -13)], a)[0] for a in range(0, 360, 60)]
    return [tube(d, "#8fd8ff", 10), stroke(d, "#e8f9ff", 3), poly(hexagon, "#ffffff")]

def candy():
    # in-game candy cane: diagonal red stripes on white
    cane = lambda fill, outlined: path("M25,43 L25,-20 A32,32 0 0 0 -39,-20 L-39,-6 A11,11 0 0 0 -17,-6 L-17,-20 "
                                       "A10,10 0 0 1 3,-20 L3,43 A11,11 0 0 0 25,43 Z", fill, outlined)
    stripes = "".join(rect(k * 20, -120, 9, 240, red, outlined=False) for k in range(-7, 8))
    return [
        '<g transform="translate(7 0)">',
        cane(white, False),
        clipped(cane("#000", False), '<g transform="rotate(-35)">%s</g>' % stripes,
                rect(14, -20, 20, 80, "#000000", outlined=False).replace('fill="#000000"', 'fill="#000000" opacity="0.12"')),
        cane("none", True),
        '</g>',
    ]

def glove():
    # in-game mittens: navy blue with a white snowflake, fluffy white cuff, red stitching
    navy = "#3f6fd8"
    navy_shade = "#2f56b0"
    hand = lambda fill, outlined: path("M-28,22 L-28,-26 C-28,-62 32,-62 32,-26 L32,22 Z", fill, outlined)
    flake = ""
    for angle in range(0, 360, 60):
        (x1, y1), (x2, y2) = rotated([(0, 0), (0, -13)], angle)
        flake += "M%.2f,%.2f L%.2f,%.2f " % (x1 + 4, y1 - 22, x2 + 4, y2 - 22)
    cuff = path("M-36,20 C-36,12 -26,12 -24,18 C-20,10 -10,10 -8,18 C-4,10 6,10 8,18 C12,10 22,10 24,18 "
                "C28,12 40,12 40,20 L40,48 C40,54 36,56 32,56 L-28,56 C-32,56 -36,54 -36,48 Z", white)
    return [
        '<g transform="translate(6 0)">',
        ellipse(-36, -4, 13, 21, navy, rotate=-28),
        shaded(hand, navy, rect(14, -64, 40, 128, navy_shade, outlined=False)),
        stroke(flake, white, 3.5),
        stroke("M-24,8 L-18,2 L-12,8 L-6,2 L0,8 L6,2 L12,8 L18,2 L24,8", red, 3),
        cuff,
        stroke("M-30,48 L36,48", snow_shade, 5),
        '</g>',
    ]

def hat():
    # in-game hood: an olive knit hat with a patterned band, earflaps and pompoms
    olive = "#a9b83e"
    olive_shade = "#8c9a2e"
    flap = "#3f8a4e"
    dome = lambda fill, outlined: path("M-44,14 C-44,-50 44,-50 44,14 Z", fill, outlined)
    diamonds = "".join(poly([(x, -18), (x + 5, -12), (x, -6), (x - 5, -12)], red, outlined=False) for x in range(-36, 37, 12))
    return [
        stroke("M-36,40 L-36,48 M36,40 L36,48", ink, 3),
        circle(-36, 52, 9, snow_shade), circle(36, 52, 9, snow_shade),
        path("M-48,8 L-48,30 C-48,44 -24,44 -24,30 L-24,8 Z", flap),
        path("M48,8 L48,30 C48,44 24,44 24,30 L24,8 Z", flap),
        circle(0, -42, 9, gold),
        dome(olive, False),
        clipped(dome("#000", False),
                path("M14,-50 C30,-30 30,0 32,20 L60,20 L60,-60 Z", olive_shade, outlined=False),
                rect(-60, -22, 120, 20, gold, width=thin), diamonds),
        dome("none", True),
        rect(-48, 6, 96, 14, flap, 6),
    ]

def sweater():
    # in-game: a green holiday sweater with a red rolled collar and red cuffs
    knit = "#4caf50"
    knit_shade = "#3a8f3e"
    body = lambda fill, outlined: path("M-22,-38 L22,-38 L48,-26 L60,22 L42,26 L36,-4 L36,46 L-36,46 L-36,-4 "
                                       "L-42,26 L-60,22 L-48,-26 Z", fill, outlined)
    pattern = "".join(poly([(x, -4), (x + 6, 3), (x, 10), (x - 6, 3)], white, outlined=False) for x in range(-24, 25, 12))
    dots = "".join(circle(x, y, 2.5, white, outlined=False) for x, y in ((-18, 24), (0, 30), (18, 24), (-9, 18), (9, 18)))
    return [
        body(knit, False),
        clipped(body("#000", False), rect(18, -50, 50, 110, knit_shade, outlined=False), pattern, dots,
                rect(-40, 36, 80, 12, red, width=thin)),
        body("none", True),
        poly([(-60, 22), (-42, 26), (-40, 36), (-60, 32)], red, width=thin),
        poly([(60, 22), (42, 26), (40, 36), (60, 32)], red, width=thin),
        rect(-20, -50, 40, 18, red, 8),
        stroke("M-12,-44 L-12,-38 M-4,-44 L-4,-38 M4,-44 L4,-38 M12,-44 L12,-38", red_shade, 2.5),
    ]

def cup():
    # in-game eggnog: a brown mug, cream with red specks, a holly sprig
    mug = "#a8683e"
    mug_shade = "#87502d"
    body = lambda fill, outlined: path("M-44,-24 L44,-24 L40,30 C38,42 30,46 20,46 L-20,46 C-30,46 -38,42 -40,30 Z", fill, outlined)
    specks = "".join(circle(x, y, 1.8, red, outlined=False) for x, y in ((-24, -26), (-12, -22), (0, -27), (10, -23), (22, -26), (-4, -21), (30, -23)))
    leaf = [(0, 0), (6, -6), (12, -4), (18, -9), (26, 0), (18, 9), (12, 4), (6, 6)]
    return [
        '<g transform="translate(-6 2)">',
        tube("M40,-12 C62,-12 62,24 38,24", mug_shade, 9),
        body(mug, False),
        clipped(body("#000", False), rect(14, -30, 40, 80, mug_shade, outlined=False)),
        body("none", True),
        ellipse(0, -24, 44, 9, "#f5e6c6"),
        specks,
        poly([(x + 18, y + 30) for x, y in rotated(leaf, -30)], green),
        poly([(x + 18, y + 30) for x, y in rotated(leaf, -150)], green),
        circle(16, 30, 5.5, red, width=thin), circle(24, 34, 5.5, red, width=thin),
        '</g>',
    ]

def cookie():
    # a gingerbread man
    dough = "#dc8c4c"
    icing = white
    body = union(
        circle(0, -36, 21, dough, outlined=False),
        rect(-56, -16, 112, 22, dough, 11, outlined=False),
        rect(-25, -22, 50, 50, dough, 14, outlined=False),
        rect(-11, 0, 22, 46, dough, 11, "translate(-14 8) rotate(16)", outlined=False),
        rect(-11, 0, 22, 46, dough, 11, "translate(14 8) rotate(-16)", outlined=False),
    )
    zigzags = ("M-48,-12 L-44,-7 L-48,-2 M48,-12 L44,-7 L48,-2 "
               "M-35,40 L-31,45 L-27,41 L-23,46 L-19,42 M35,40 L31,45 L27,41 L23,46 L19,42")
    return [
        body,
        stroke(zigzags, icing, 3),
        eye(-8, -40, 4), eye(8, -40, 4),
        stroke("M-9,-29 Q0,-22 9,-29", icing, 3),
        circle(-15, -31, 4, "#ffa3b5", outlined=False), circle(15, -31, 4, "#ffa3b5", outlined=False),
        circle(0, -4, 5, red, width=thin), circle(0, 10, 5, green, width=thin),
    ]

def sock():
    # a stocking
    leg = lambda fill, outlined: path("M-18,-34 L22,-34 L22,16 C22,46 -6,58 -38,54 C-58,50 -56,20 -36,16 L-18,12 Z", fill, outlined)
    cuff = lambda fill, outlined: rect(-26, -58, 56, 26, fill, 6, outlined=outlined)
    return [
        '<g transform="translate(14 0)">',
        leg(red, False),
        clipped(leg("#000", False),
                rect(8, -40, 40, 100, red_shade, outlined=False),
                rect(-60, -14, 120, 11, green, width=thin),
                circle(-48, 42, 17, white, width=thin),
                circle(26, 36, 14, white, width=thin)),
        leg("none", True),
        shaded(cuff, white, rect(-30, -40, 64, 12, snow_shade, outlined=False)),
        '</g>',
    ]

def deer():
    # a reindeer face: antlers and a red nose
    fur = "#c27a3e"
    fur_shade = "#a8642e"
    antler = "#8a5228"
    antlers = ("M-14,-30 C-20,-42 -28,-48 -40,-56 M-25,-43 C-34,-44 -40,-40 -46,-33 M-31,-48 C-31,-55 -28,-58 -24,-61 "
               "M14,-30 C20,-42 28,-48 40,-56 M25,-43 C34,-44 40,-40 46,-33 M31,-48 C31,-55 28,-58 24,-61")
    head = lambda fill, outlined: ellipse(0, 4, 33, 40, fill, outlined=outlined)
    return [
        tube(antlers, antler, 7),
        ellipse(-38, -14, 18, 9, fur, rotate=25), ellipse(38, -14, 18, 9, fur, rotate=-25),
        ellipse(-38, -14, 10, 4, "#ffb8c6", rotate=25, outlined=False), ellipse(38, -14, 10, 4, "#ffb8c6", rotate=-25, outlined=False),
        shaded(head, fur, rect(14, -40, 30, 90, fur_shade, outlined=False)),
        ellipse(0, 28, 23, 17, "#f0d2a8"),
        eye(-13, -4, 6), eye(13, -4, 6),
        stroke("M-7,36 Q0,41 7,36", ink, thin),
        circle(0, 20, 10, red),
        circle(-3, 16, 3, white, outlined=False),
    ]

def house():
    # a cottage under snow, windows lit
    wall = "#ff8f5a"
    wall_shade = "#e8733f"
    walls = lambda fill, outlined: rect(-40, -6, 80, 56, fill, outlined=outlined)
    window = "#ffe066"
    roof = ("M-58,4 L0,-46 L58,4 C54,12 48,6 44,12 C40,18 34,10 30,14 C24,20 18,12 12,14 "
            "C4,16 -2,10 -8,14 C-14,18 -20,10 -26,14 C-32,18 -38,10 -44,12 C-50,14 -54,10 -58,4 Z")
    return [
        rect(20, -44, 14, 30, red, 2),
        rect(17, -50, 20, 9, white, 4),
        walls(wall, False),
        clipped(walls("#000", False), rect(14, -10, 40, 70, wall_shade, outlined=False)),
        walls("none", True),
        path(roof, white),
        rect(-30, 16, 18, 18, window, 2), stroke("M-21,16 L-21,34 M-30,25 L-12,25", ink, thin),
        rect(12, 16, 18, 18, window, 2), stroke("M21,16 L21,34 M12,25 L30,25", ink, thin),
        rect(-8, 26, 16, 24, "#a8642e", 3),
    ]

icons = [tree, gift, bell, snowman, snowflake, candy, glove, hat, sweater, cup, cookie, sock, deer, house]
