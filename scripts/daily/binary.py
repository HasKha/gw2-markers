#
# binary: 0001 to 1110, always four digits, on the same geysers as the numbers
# set. a joke set, hard on purpose: it breaks the naming rules knowingly.
#
# the digits are the numbers set's own 1 and 0, cut out of its 10.png and set
# side by side with the spacing they have there.
#

from daily.common import *

# where each glyph sits in Data/numbers/10.png, in pixels: (left, top, width, height),
# with a little margin around the outline. the two are 21px apart there.
glyphs = {"1": (123, 151, 88, 210), "0": (227, 151, 163, 210)}
spacing = 21
digit_height = 80  # in the 128 box, before fitting

def number(value):
    text = format(value, "04b")
    def draw():
        scale = digit_height / glyphs["1"][3]
        widths = [glyphs[d][2] * scale for d in text]
        gap = (spacing - 4) * scale  # the margins added around each glyph overlap the spacing
        x = -(sum(widths) + gap * (len(text) - 1)) / 2
        parts = []
        for d, width in zip(text, widths):
            parts.append(image("Data/numbers/10.png", x, -digit_height / 2, width, digit_height, crop=glyphs[d]))
            x += width + gap
        return parts
    draw.__name__ = text
    draw.fit = "height"
    draw.fit_height = 0.5  # four wide digits: kept lower than one letter, so they need less narrowing
    return draw

icons = [number(value) for value in range(1, 15)]
