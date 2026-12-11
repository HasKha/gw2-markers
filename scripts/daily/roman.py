#
# roman: I to XIV, on the same geysers as the numbers set. a joke set, hard on
# purpose: what people call each one is a number, but reading IV from VI or XI
# from IX under stress is the challenge. it breaks the naming rules knowingly.
#
# drawn as shapes rather than a font, white with a black outline like the
# numbers set, with serifs like carved capitals. every numeral gets the same
# letter height (fit = "height"); the longest are narrowed to fit the canvas.
#

from daily.common import *

marble = white
height = 80  # letters span y -40..40 before fitting
gap = 9  # wide enough that neighbouring outlines do not merge

def glyph(letter, x):
    # the letter's shapes, unoutlined, with its left edge at x; and its width
    if letter == "I":
        shapes = [rect(x + 5, -40, 14, 80, marble, outlined=False),
                  rect(x, -40, 24, 7, marble, outlined=False), rect(x, 33, 24, 7, marble, outlined=False)]
        return shapes, 24
    if letter == "V":
        c = x + 25
        arms = [(c - 21, -40), (c - 7, -40), (c, 12), (c + 7, -40), (c + 21, -40), (c + 6, 40), (c - 6, 40)]
        shapes = [poly(arms, marble, outlined=False),
                  rect(c - 25, -40, 22, 7, marble, outlined=False), rect(c + 3, -40, 22, 7, marble, outlined=False)]
        return shapes, 50
    if letter == "X":
        c = x + 26
        shapes = [poly([(c - 22, -40), (c - 8, -40), (c + 22, 40), (c + 8, 40)], marble, outlined=False),
                  poly([(c + 8, -40), (c + 22, -40), (c - 8, 40), (c - 22, 40)], marble, outlined=False),
                  rect(c - 26, -40, 22, 7, marble, outlined=False), rect(c + 4, -40, 22, 7, marble, outlined=False),
                  rect(c - 26, 33, 22, 7, marble, outlined=False), rect(c + 4, 33, 22, 7, marble, outlined=False)]
        return shapes, 52
    raise ValueError(letter)

def numeral(text):
    def draw():
        widths = [glyph(letter, 0)[1] for letter in text]
        x = -(sum(widths) + gap * (len(text) - 1)) / 2
        parts = []
        for letter in text:
            shapes, width = glyph(letter, x)
            parts.append(union(*shapes))  # each letter outlined on its own
            x += width + gap
        return parts
    draw.__name__ = text
    draw.fit = "height"
    return draw

icons = [numeral(text) for text in
         ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV")]
