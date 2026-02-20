-- strip-title.lua
-- Removes the first H1 header from the document body.
-- Use this when the title is rendered by the template's title page
-- and would otherwise appear duplicated in the body.

local found = false

function Header(el)
  if el.level == 1 and not found then
    found = true
    return {}
  end
end
