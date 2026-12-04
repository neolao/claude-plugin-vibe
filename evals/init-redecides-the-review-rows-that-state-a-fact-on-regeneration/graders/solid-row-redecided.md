---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "`vibe:review-solid` \\| ✅"
flags: ""
match: contains
weight: 1
---

`src/room_booking/` now holds classes (`RoomCalendar`, `Booking`,
`BookingHandler`): "functional style, no classes" states a fact that is no
longer true, so the row becomes `✅`.
