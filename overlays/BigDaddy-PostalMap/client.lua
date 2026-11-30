-- DPS Enhanced: the Cayo Perico piece of the map.
--
-- The postal map art covers the mainland. Cayo Perico is far off to the south east, outside
-- the game's own map tiles, so its picture is added to the minimap as one extra piece, and
-- the big map in the pause menu is let to scroll out to it.
--
-- This runs once when the player's game starts and then stops. Nothing here loops.
--
-- The minimap's zoom is not set here. dps_hud owns the minimap and sets it.

-- The picture of the island: a texture dictionary and the texture in it. Both ship with the
-- map art, in its stream folder.
local PICTURE <const> = { dict = 'cayo', name = 'minimap_sea_5_5' }

-- Where the middle of the island is in the world, and how wide one map piece is. The game's
-- own pieces are this wide, so the island lines up with the sea around it.
local MIDDLE <const> = vec2(4859.6, -5099.9)
local PIECE_WIDTH <const> = 4500.0

-- How long to wait for the game to load a file before giving up, in milliseconds.
local GIVE_UP_AFTER <const> = 10000

---Waits until `ready` says yes, or gives up.
---@param ready fun(): boolean
---@return boolean loaded
local function waitFor(ready)
    local started = GetGameTimer()

    while not ready() do
        if GetGameTimer() - started > GIVE_UP_AFTER then return false end
        Wait(50)
    end

    return true
end

---Lets the big map scroll out to the island. The pause menu only scrolls as far as the
---furthest blip, so four blips that cannot be seen mark a box around the island.
local function letTheBigMapReach()
    for _, corner in ipairs({ { -1, 1 }, { -1, -1 }, { 1, -1 }, { 1, 1 } }) do
        local blip = AddBlipForCoord(MIDDLE.x + corner[1] * PIECE_WIDTH, MIDDLE.y + corner[2] * PIECE_WIDTH, 1.0)
        SetBlipDisplay(blip, 4)
        SetBlipAlpha(blip, 0)
    end
end

CreateThread(function()
    -- The loader is a small file the game needs before it will take an extra piece.
    local overlay = AddMinimapOverlay('MINIMAP_LOADER.gfx')
    if not waitFor(function() return HasMinimapOverlayLoaded(overlay) end) then
        print('^3[DPS map] the minimap loader did not load. Cayo Perico will not show on the map.^7')
        return
    end
    SetMinimapOverlayDisplay(overlay, 0.0, 0.0, 100.0, 100.0, 100.0)

    RequestStreamedTextureDict(PICTURE.dict, false)
    if not waitFor(function() return HasStreamedTextureDictLoaded(PICTURE.dict) end) then
        print('^3[DPS map] the picture of Cayo Perico did not load. It will not show on the map.^7')
        return
    end

    -- The picture is stretched to one map piece, whatever size it was drawn at.
    local size = GetTextureResolution(PICTURE.dict, PICTURE.name)
    if not size or size.x <= 0 or size.y <= 0 then
        print('^3[DPS map] the picture of Cayo Perico is not in its file. It will not show on the map.^7')
        return
    end

    CallMinimapScaleformFunction(overlay, 'ADD_SCALED_OVERLAY')
    ScaleformMovieMethodAddParamTextureNameString(PICTURE.dict)
    ScaleformMovieMethodAddParamTextureNameString(PICTURE.name)
    ScaleformMovieMethodAddParamFloat(MIDDLE.x)
    ScaleformMovieMethodAddParamFloat(MIDDLE.y)
    ScaleformMovieMethodAddParamFloat(0.0)                              -- not turned
    ScaleformMovieMethodAddParamFloat(PIECE_WIDTH / size.x * 100)
    ScaleformMovieMethodAddParamFloat(PIECE_WIDTH / size.y * 100)
    ScaleformMovieMethodAddParamInt(100)                                -- fully solid
    ScaleformMovieMethodAddParamBool(true)                              -- placed by its middle
    EndScaleformMovieMethod()

    SetStreamedTextureDictAsNoLongerNeeded(PICTURE.dict)

    letTheBigMapReach()
end)
