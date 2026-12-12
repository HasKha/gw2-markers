-- HasKha's markers: pack script, run by Blish HUD Pathing and Markus.

-- Ura toxic geyser "daily" icons.
--
-- Data/daily/<set>/<geyser>.png holds the sets below, 14 icons each, numbered
-- 1.. in both, in the same order as the numbers set. Each day at daily reset
-- (00:00 UTC) the markers move on to the next set, cycling forever. To add a set,
-- add its folder and its name here: w8.xml does not change.
--
-- Each marker's iconFile is set 1, which is what an overlay without scripting
-- (TacO) shows. script-once points the marker at the set to show when it loads,
-- and script-tick moves it on if reset passes or the choice changes while the
-- map is open. For the sets in daily_upright, script-tick also keeps each
-- marker upright and facing the character; the others, and TacO, show the usual
-- billboard.
--
-- Players can pin one set instead, from the Scripts menu (HasKha's Markers >
-- Ura geyser icons) or the script console: HaskhaDailySelect(3) pins set 3,
-- HaskhaDailySelect(0) goes back to a new set every day. The choice is kept in
-- Storage across sessions.

-- cycle order, set k in Data/daily/k. scripts/daily_icons.py keeps this in sync.
local daily_sets = { "wintersday", "animals", "roman", "binary", "hex", "@", "unaware squad" }

-- sets (by name) whose markers stand upright and face the character
local daily_upright = { ["unaware squad"] = true }

local daily_storage_ns = "haskha"
local daily_storage_key = "ura_daily_set"

-- 0 for a new set every day, or the set pinned
local daily_choice = tonumber(Storage:ReadValue(daily_storage_ns, daily_storage_key)) or 0
if daily_choice < 0 or daily_choice > #daily_sets then daily_choice = 0 end

-- Pathing's os.time() is the local wall clock counted as if it were UTC;
-- os.time(os.date("!*t")) is the real unix time.
local function dailySet()
    if daily_choice > 0 then return daily_choice end
    local day = os.time(os.date("!*t")) // 86400
    return day % #daily_sets + 1
end

local daily_shown = {} -- geyser: the set its marker shows
local daily_turned = {} -- geyser: true while its marker is rotated, not a billboard
local daily_checked_at = nil -- os.time() of the last check, to check once a second
local daily_current = nil

function HaskhaDailyGeyser(marker, geyser)
    local set = dailySet()
    marker:SetTexture(string.format("Data/daily/%d/%d.png", set, geyser))
    daily_shown[geyser] = set
end

-- Stands the marker upright and turns it, about the vertical only, to face the
-- character, instead of the default billboard that tilts to face the camera.
-- Pathing's marker quad lies flat (in X,Y; Z is up, as in Position, where
-- xpos,zpos,ypos become X,Y,Z). SetRot takes radians, applied about X, then Y,
-- then Z: X by 90 degrees stands it up, Z by yaw turns it. The yaw puts the
-- quad's axes where the billboard puts them (its Z pointing from the character
-- to the marker, as the billboard's points from the camera), so the icon reads
-- the same way round, not mirrored. Setting a rotation also turns off the
-- billboard's on-screen size limits, so far away it shrinks like the world.
local function faceCharacter(marker)
    local player = Mumble.PlayerCharacter.Position
    local at = marker.Position
    marker:SetRot(math.pi / 2, 0, math.atan(at.X - player.X, player.Y - at.Y))
end

function HaskhaDailyGeyserTick(marker, gameTime, geyser)
    local now = os.time()
    if now ~= daily_checked_at then
        daily_checked_at = now
        daily_current = dailySet()
    end
    if daily_shown[geyser] ~= daily_current then
        HaskhaDailyGeyser(marker, geyser)
    end
    if daily_upright[daily_sets[daily_shown[geyser]]] then
        faceCharacter(marker)
        daily_turned[geyser] = true
    elseif daily_turned[geyser] then
        marker.RotationXyz = nil -- no rotation: back to the billboard
        daily_turned[geyser] = nil
    end
end

-- Scripts menu: one checkable entry per choice, [0] being the daily cycle
local daily_menu = Menu:Add("HasKha's Markers", nil):Add("Ura geyser icons", nil)
local daily_menu_items = {}

function HaskhaDailySelect(choice)
    choice = tonumber(choice) or 0
    if choice < 0 or choice > #daily_sets then
        return "no such set: pick 0 (a new set every day) or 1 to " .. #daily_sets
    end
    daily_choice = choice
    Storage:UpsertValue(daily_storage_ns, daily_storage_key, tostring(choice))
    daily_checked_at = nil -- markers on the map switch at their next tick
    for item_choice, item in pairs(daily_menu_items) do
        item.Checked = item_choice == choice
    end
end

daily_menu_items[0] = daily_menu:Add("Daily set", function() HaskhaDailySelect(0) end, true, daily_choice == 0,
    "Change the icons at every daily reset")
for set, name in ipairs(daily_sets) do
    daily_menu_items[set] = daily_menu:Add(string.format("Set %d: %s", set, name), function() HaskhaDailySelect(set) end,
        true, daily_choice == set)
end
