#
# unaware squad: the squad's Quagsire emotes, as they are. a joke set: it breaks
# the style rules knowingly (painted art, no outlines, the same face on every
# icon), so it is called by the prop or mood, not the animal.
#
# called: poet drunk pain teaching sulfuric cold dead ptsd shard pregnant toilet
# typing aware despair
# (shard and sulfuric are the plain unaware with a red shard or a sulfuric
#  geyser marker over its head. left out: the plain unaware, too close to the
#  pink aware, comm and fixate.)
#
# all handmade: Data/daily/7/<n>.png is the only copy of each, kept as it is
# when the set is rebuilt. they were made from the emotes (teaching and aware
# were webp; typing is animated, its first frame) by drawing each at its own
# aspect ratio with image() and fitting it like any other icon, then shrinking
# with pngshrink.py.
#

from daily.common import *

name = "unaware squad"  # in the scripts menu

icons = [handmade(called) for called in [
    "poet", "drunk", "pain", "teaching", "sulfuric", "cold", "dead",
    "ptsd", "shard", "pregnant", "toilet", "typing", "aware", "despair",
]]
