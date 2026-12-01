# G1 — Thanh Hà Trấn playable

Build: `index.html`, commit `2575c3c11721ed2482363edcbcba793198fee928`, Git blob `73efa130aee8b64c777923e0876cc0ab4e9c4e04`, SHA-256 `c790b7498f30d5cb467575fb046c35e2794ce84c2d95d94f5809d795678075f3`.

Single offline HTML, no external assets/APIs. 8 locations, 5 beast types, 6 autonomous actors, 4 initial routes, 3 treasure choices plus refusal, 4 cultivation stages including mortal, 4 Dao Thai traits that can combine, 2 recipes, 3 gear crafting recipes, trade, farming, journal and save v2 (browser + JSON import/export). IDs linked selectively to N4.11; game-only additions use G1 IDs. No author-only secrets and no changes to novel chapters.

Local Chromium DOM test via set_content, desktop 1440x900, no page errors; browser storage mocked because navigation is blocked by environment policy. 22 assertions including action availability and 9 additional Node engine assertions (crafting, alchemy, breakthrough, alternative treasure without Dao Thai, talisman/death, invalid action). Actual file:// navigation, native storage persistence, import/export and mobile not independently verified. No claim of full N4.12 or whole-world integration. Remaining: richer branching events, NPC negotiation/conflict, additional equipment and active abilities, data-driven economy and regional expansion.
