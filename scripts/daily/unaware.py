#
# unaware squad: the squad's Quagsire emotes, as they are. a joke set: it breaks
# the style rules knowingly (painted art, no outlines, the same face on every
# icon), so it is called by the prop or mood, not the animal.
#
# called: comm drunk pain teaching unaware cold dead ptsd poet pregnant toilet
# typing aware despair
# (fixate, the one with the purple fixation marker, is left out. the plain
#  unaware is in although it is close to the pink aware: color tells them apart.)
#
# all handmade: Data/daily/7/<n>.png is the only copy of each, kept as it is
# when the set is rebuilt. they were made from the emotes (teaching and aware
# were webp; typing is animated, its first frame) by drawing each at its own
# aspect ratio with image() and fitting it like any other icon, then shrinking
# to 64 colors: that bands the shading a little at full size, but not visibly
# at marker size, and saves over 40% (724k at 256 colors, 394k at 64).
#

from daily.common import *

name = "unaware squad"  # in the scripts menu

icons = [handmade(called) for called in [
    "comm", "drunk", "pain", "teaching", "unaware", "cold", "dead",
    "ptsd", "poet", "pregnant", "toilet", "typing", "aware", "despair",
]]
