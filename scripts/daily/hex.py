#
# hex: 1 to E, on the same geysers as the numbers set (1 to 9, then A=10 to
# E=14). a joke set, hard on purpose: it breaks the naming rules knowingly.
#
# 1 to 9 are the numbers set's own digits, rescaled to fill the icon; A to E
# are set in Segoe UI Bold, the closest installed match to their typeface,
# white with an outline as thick, relative to the letter, as theirs.
#

from daily.common import *

numbers_font = "Segoe UI"
numbers_weight = 700
# the numbers set's outline is ~6.3% of the digit's height. at font-size 120 a
# capital is ~84 high, so ~5.3 shows; the stroke is drawn under the fill, so twice that
numbers_outline = 11

def letters(text):
    # text in the numbers set's style
    return ['<text x="0" y="0" text-anchor="middle" font-family="%s" font-weight="%d" font-size="120" fill="%s" '
            'stroke="%s" stroke-width="%s" stroke-linejoin="round" paint-order="stroke">%s</text>'
            % (numbers_font, numbers_weight, white, ink, numbers_outline, text)]

def character(value):
    text = format(value, "X")
    if value <= 9:
        draw = lambda: [image("Data/numbers/%d.png" % value)]
    else:
        draw = lambda: letters(text)
    draw.__name__ = text
    draw.fit = "height"
    return draw

icons = [character(value) for value in range(1, 15)]
