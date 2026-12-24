# Pugh Trips

Phone app for trip itineraries: Today view, day-by-day plan with live weather (Open-Meteo), map, bookings, checklist, money converter, emergency info, Spanish phrases. Reusable for any trip.

## How the data works
- Readable trip files live in `private/` (git-ignored, never published). One JSON file per trip, e.g. `private/chile-2026.json`.
- The passcode is in `private/passcode.txt` (git-ignored).
- `python scripts/build.py` encrypts every `private/*.json` into `trips/<id>.enc.json` (AES-256-GCM, PBKDF2 250k) and writes `trips/index.json`.
- The app asks for the passcode once per phone, then decrypts in the browser.

## Edit or add a trip
1. Edit or copy `private/chile-2026.json` (schema: places, bookings, days[items], checklist, packing, info).
2. `python scripts/build.py`
3. Commit and push; GitHub Pages publishes from the main branch.

Day fields: `wx` = place key used for the weather; `wxParts` = optional [{label, place, from, to}] for morning/afternoon/evening weather at different places (without it, all three use `wx`); `flex` = swap note (a "clear" flex day gets the clearest-day helper).
Item fields: time, title, kind (flight/car/home/see/eat/shop/hike/relax/booking), place, booking, text, hours, cost, drive, tips[], links[[name,url]], contact[[name,url]].
Booking status: booked / todo / check.
