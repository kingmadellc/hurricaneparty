# Hurricane Party — Build 12 Commerce System Analysis & Build 13 Redesign

[Interactive study page](https://cursor.com/canvas/store-4f43aa89-856b-45e7-95c9-b0be76362f89/71995b78-0390-4ed9-8235-eaa63a983a0f) · Filed from Matt's Build 12 playtest feedback, 18 December 2026.

*Study of the Build 12 source (FirstPrint/, Art/, Playtest/). Build 12 "Hang Time", 17 December 2026. Prepared 18 December 2026.*

Matt's feedback: *"the in-game commerce system feels weird and broken. It's all text based, confusing, and it seems like you start off with stuff when you really shouldnt. It should be clear what you don't have and what you do have."*

---

## 1. Where commerce lives in Build 12

"Commerce" in Build 12 is spread across three separate menus that do not share a vocabulary, plus a closed brass economy underneath.

| Concern | File | Key symbols / lines |
|---|---|---|
| Economy state | FirstPrint/ride.h | struct Town (301–335): credits, planks, bells, taken, carry, paint, home, repairs, wheels, swaps, keeps.finds, album |
| Shops & goods | FirstPrint/ride.h | enum Shop (235), enum Deal (236), struct Dock docks[] (242–250), Drift floats[] (255–265) |
| Crew offers | FirstPrint/ride.h, journey.inl | enum Coop (234); Town::cooperate (journey.inl 14–38); Ride::cooperate (39–45) |
| Counter trades | FirstPrint/neighbours.inl | Town::trade (55–79); conservation check in Town::valid (50–53) |
| Bell pickup / sale | FirstPrint/tow.inl 199–214; sling.inl 37–47 | packCatch (bells capped at 3, line 206); String Bag bankBrass |
| Transaction commit | FirstPrint/ledger.inl | Session::transact (96–117); Menu::arrive default row (329–339) |
| Counter / crew input | FirstPrint/play.cpp | 721–735 (navigation, left/right page swap, double-press confirm 483–486) |
| Counter UI | FirstPrint/station.inl | Page::Counter block 172–243; inventory line 177–181; rows 182–201; detail/receipt text 206–232 |
| Counter chrome | FirstPrint/counter_cards.inl | House shops[] 8–23; houseReply 25–35; shopLetterhead 36–53; replyStrip 54–63 |
| Crew UI | FirstPrint/market.inl | market() 2–76 |
| Shop 3D backdrop | FirstPrint/counter_view.inl | insideShop 4–47 |
| Wardrobe / ownership | FirstPrint/wardrobe.h | Look (4–11), fittings[] (17–33), starters[] (36–43), kitOwned (45–47), layerOpen (52–54), Closet (59–103) |
| Locker UI | FirstPrint/fitting_room.inl | fittingMenu 45–134; fittingRoom preview 4–44 |
| Locker input | FirstPrint/play.cpp | Page::Rider 655–720; try-on of locked vests 709–711; Menu::model 439–460 |
| Settings / closet persistence | FirstPrint/play.cpp 95–195; play.h 37–76 | Closet saved in settings-v12.txt, not in the town |
| Save import | FirstPrint/first_visit.inl 39–85; windows.cpp 171–178 | openEdition imports Builds 11→7 town + settings |
| Board finishes (render) | FirstPrint/rider.cpp 20–29, 749 | boardMesh paints stripes from town.paint |
| UI primitives | FirstPrint/render.h 13–40 | DrawTextAtlas: rect, triangle, line, oval, art(Plate), text, photo |
| Race unlocks (separate ledger) | FirstPrint/race_book.h 9–12 | Blacktip Orca / Jet Gator |

The engine is native C++ with D3D11. All menu UI is immediate-mode drawing into a 1600×900 safe frame via DrawTextAtlas (rects, lines, ovals, triangles, text, and atlas art plates). There is no widget/layout system and no item icon atlas today.

---

## 2. Root-cause diagnosis

### 2.1 Why the player appears to start with stuff they shouldn't

**Cause A — Six of ten life vests are owned on a brand-new town (primary cause).**
wardrobe.h 45–47:
    inline bool kitOwned(const Town& t,int id){
        return id<6||(id<9?t.returned(Kit+id-6):t.album==127);
    }
id<6 means vest colors 0 Flare, 1 Marigold, 2 Sea glass, 3 Orchid, 4 Ocean and 5 Flamingo are owned before the player has done anything. Only Encore (6, return Kit's guitar), Fish camp (7, return Cora's tackle), Airwaves (8, return Sol's radio) and Sunset (9, finish the wedding album) are earned. In "Mae's gear" the player can cycle Life vest through six colors immediately, so the locker reads as a stocked wardrobe.
The Build 12 closet test encodes this as intended behavior: tests/closet_checks.inl 93–103 ("preview locked items without equipping them") presses next six times from Flare and expects the saved jacket to land on 5 (Flamingo), i.e. vests 1–5 are free.

**Cause B — Every cosmetic option outside the three lost-and-found layers is free.**
- Base outfit: Separates and Black wetsuit (fittings[Look::Base], wardrobe.h 29) — both free.
- Top: Night suit, Surf tee, Sleeveless, Race jersey (4) — all free.
- Leggings: Olive, Ink, Navy, Wine, Teal, Slate (6) — all free.
- Eyewear: Off, Night drive, Sunrise, Pool blue (4) — all free.
- Piercings: None, Studs, Hoops, Brow ring, Hoops + nose (5) — all free.
Only the shield, team jersey and hip pack are gated (layerOpen, wardrobe.h 52–54, checks keeps.finds).
That gives a fresh profile **27 free wearable options** (6 vests + 2 base outfits + 4 tops + 6 leggings + 4 eyewear + 5 piercings) against **7 earnable ones** (4 reward vests + 3 lost-and-found layers).

**Cause C — Legacy Build 5 migration can silently switch the base outfit.**
play.cpp 122–128: when a cast5 settings block is read, if Shirt, Jacket and Bottom are all 0, Base is forced to 1 (Black wetsuit). Harmless for most players, but it is another path where the worn look changes without the player choosing it.

**Cause D — Build 12 imports earlier towns and settings on first launch.**
first_visit.inl 60–85 (openEdition) and 39–59 (importVersion): if no TwelfthRide town exists, the newest of Builds 11, 10, 9, 8, 7 is copied wholesale — credits, bells, planks, paint (board finishes), repairs, wheels (Mudskipper), returned items, album, keeps.finds — and the earlier settings file, which carries the Closet. windows.cpp 173 calls it at startup. A developer machine that has played earlier builds therefore starts Build 12 with earned vests, finishes, wheels and a customized outfit, with no on-screen note that progress was carried over. The README documents this ("The first start checks for a Build 11 town…"), but the player never sees it.
Also, "Start a fresh town" (ledger.inl 86–95, TownStore::fresh) resets the Town only; it keeps Settings, so the closet (vest choice, separates, shades) survives a fresh town.

**Not a cause:** a truly fresh Town{} starts with credits 0, bells 0, planks 0, paint 0, wheels 0, home 0, repairs 0 (ride.h 302–306). Currency and board finishes are clean at start. The "starts with stuff" feeling comes from the wardrobe, not the wallet.

### 2.2 Why owned vs. unowned vs. equipped vs. locked is confusing

1. **Equipped is never labeled.** The locker shows one value per slot ("< Sea glass >"). Nothing says which value is worn, which are owned, or which are locked until you land on a locked one.
2. **Locked vests are shown as if being tried on, and the saved choice changes while browsing.** play.cpp 709–711: browsing onto a vest you do not own sets menu.tryOn and leaves the stored jacket at the last owned value. cycling six times leaves cast jacket = 5 (Flamingo) even though the preview showed Encore. tests/closet_checks.inl 103 asserts exactly this. The player sees one vest, the save holds another.
3. **"In locker" means "hidden", not "owned".** fitting_room.inl 94–95: while the wetsuit or jersey is worn, the Top / Life vest / Leggings values read "In locker"; with the shield on, Eyewear reads "In locker". Meanwhile the Palmetto poster uses "IN LOCKER" to mean "found / available" (fitting_room.inl 60). Same phrase, opposite meanings.
4. **At least nine status words for four states.** OWNER, HOME (counter, station.inl 186), DONE, OWNED (187), "1 STACK", "+6", "-4", "-8"; TRADED, LIFT, PICKUP FIRST, BARTER, "1 BELL", "6 CREDITS" (market.inl 12–16); "Find in town", "In locker", "/ Locked" (fitting_room.inl 93–96); IN LOCKER / IN TOWN (60). No consistent LOCKED / BUY / OWNED / EQUIPPED language.
5. **Unavailable rows are only dimmed.** station.inl 194–200 and market.inl 30–35 grey the label and price when a trial trade fails, but give no reason until the player presses A. The reason then appears as the shopkeeper's line in the reply strip at the bottom right (station.inl 224–228), far from the row.
6. **Ownership of board finishes is only visible at the counter that sells it** ("OWNED" in the price column, station.inl 187). There is no inventory view of owned finishes, and only one finish can be worn-looking at a time on the board (rider.cpp 20–29 draws stripes for every set bit, so buying several finishes stacks stripes rather than choosing one).
7. **Two storage locations.** Ownership lives in the Town (home, album, keeps.finds, paint, wheels); the chosen look lives in Settings (closet). A fresh town keeps the old look, which makes the wardrobe look "pre-owned".

### 2.3 How the text-based shop is rendered and navigated, and where it breaks

**Rendering.** Page::Counter (station.inl 172–243) draws a 710×778 letterhead panel (counter_cards.inl 36–53), a one-line text inventory "N credits  N bells  N stacks" (177–179), a cargo line "TOW / EMPTY" (180–181), then a vertical list of 5–7 text rows (191–201), each with an action name on the left and a price token on the right. A one-line description sits under the list (206–210), and a separate reply strip with the shopkeeper is drawn bottom right (212–232). The shop interior behind is a paused 3D view (counter_view.inl 4–47). Page::Market (market.inl) is a second text list of crew offers. There are no pictures of any item anywhere.

**Navigation.**
- Up/down moves through rows (play.cpp 731).
- Left/right swaps the whole page between Counter and Market when the counter has a crew (play.cpp 727–729). Left/right therefore changes screens instead of changing a value, which is unexpected for a pad.
- Every action needs two presses: confirm() (play.cpp 483–486) sets Notice::Confirm on the first press and fires on the second. This applies even to actions that will fail.
- Arriving at a counter picks a default row by context (ledger.inl 334–338): the return row if carrying the owner's item, the crew row at a hub counter, Sell if holding brass, Fix if holding planks, else Buy. At Kit, Cora and Sol the cursor therefore starts on "Recovery crew", not on the shop's own rows.
- B from Market goes back to Counter; B from Counter leaves (play.cpp 726).

**Breakdowns.**
1. Rows mix verbs (Return, Sell, Buy, Repair) with a product (Board finish) and a doorway (Recovery crew). It is a list of commands, not a shop.
2. The crew page is hidden behind left/right with only a hint line (station.inl 211).
3. Fish Camp and Water Tower counters have only 3 deals (play.h 248: deals() returns 3 when counter>=Shops) — no repairs or finishes there — so counters look inconsistent.
4. Prices are deltas ("+6", "-4"), not prices, and brass/planks/credits conversions are invisible (bell → 6 credits; plank → 4 credits; bell → 2 planks at crew).
5. Results are prose in a side panel; nothing on the row changes visually except the price token after success.
6. Double-press confirm adds friction and, on failure, the second press just reports "unavailable".

### 2.4 Economy audit: sources vs. sinks

**Currencies.** Brass bells (held, max 3, tow.inl 206), credits, planks (max 3).

**Sources.**
- Bells placed: 12 on Palmetto Key (floats 14–25), 1 in Pelican Cut (27), 1 on Sawgrass Ridge (29) = 14 (ride.h 255–265). Bells respawn after a storm spill (storm_tally.inl 74–82 clears taken bits), so supply per session is bounded by placement but can recur across storms.
- Sell a bell at a counter: +6 credits (neighbours.inl 64–66). String Bag sling sells all held bells at +6 each (sling.inl 37–47).
- Crew swap: 1 bell → 2 planks, once per region (journey.inl 19–21).
- Sell a plank at crew: +4 credits (journey.inl 22–24).
- Missions, favors, tricks, photos, album and lost-and-found finds pay **no currency**. They pay favors, vests and layers. Race wins pay inflatable unlocks (race_book.h 9–12), outside the town ledger.
- The conservation rule (neighbours.inl 50–53): 6·sales + 2·trades = credits + 4·(planks + repairs) + 8·popcount(paint) + 6·wheels. Every credit traces back to a bell.

**Sinks.**

| Sink | Cost | Count | Total |
|---|---|---|---|
| Plank (for repairs) | 4 credits | up to 5 repairs | 20 |
| Board finish | 8 credits | 5 (Key shops) | 40 |
| Mudskipper wheels | 6 credits or 1 bell | 1 | 6 |
| **All sinks** | | | **66 credits** |

**Supply.** 14 bells × 6 = 84 credits if all sold; swapping bells for planks is worth up to 8 credits per bell (2 planks × 4), slightly more. Supply exceeds all sinks by ~27%, and after the Mudskipper and repairs there is little left to want: cosmetics are free, so credits pile up with nothing to buy. Repairs cost planks and give world changes (benefits[], postcard.inl 14–17) but no player-facing reward.

**Pacing problems.**
- Nothing to spend on early except planks; the first purchase a new player can make is a plank they may not need.
- The only cosmetic sink (board finishes) is cosmetic striping with "Same speed" (station.inl 209).
- Credits are earned only by collecting brass, never by tricks or missions, so skill play doesn't feed the shop.

---

## 3. Build 13 Commerce System Overhaul

### 3.1 Clean starter inventory vs. earned progression

**Starter (fresh profile):** black wetsuit, the default board with no finish, no vest colors other than the one shown under separates (Flare), Night suit top, Olive leggings, no eyewear, no piercings, 0 credits, 0 bells, 0 planks. Everything else is visible in the shop as LOCKED or BUY.

| Item group | Build 12 at fresh start | Build 13 at fresh start | Build 13 unlock / price |
|---|---|---|---|
| Black wetsuit | Owned (starter) | Owned, equipped (starter) | — |
| Separates base | Owned | Owned | — |
| Life vest: Flare | Owned, starter color | Owned (starter separates color) | — |
| Life vests: Marigold, Sea glass, Orchid, Ocean, Flamingo | **Owned (free)** | **Not owned** | Buy 10 / 10 / 14 / 14 / 18 credits at Jo's Surf Shop |
| Encore vest | Earned: Kit's guitar | Same | Earned |
| Fish camp vest | Earned: Cora's tackle | Same | Earned |
| Airwaves vest | Earned: Sol's radio | Same | Earned |
| Sunset vest | Earned: wedding album | Same | Earned |
| Tops: Surf tee, Sleeveless, Race jersey | Free | Not owned | Buy 6 / 6 / 12 |
| Leggings: Ink, Navy, Wine, Teal, Slate | Free | Not owned | Buy 5 each |
| Eyewear: Night drive, Sunrise, Pool blue | Free | Not owned | Buy 6 each; or find (optional) |
| Piercings: Studs, Hoops, Brow ring, Hoops + nose | Free | Not owned | Buy 4 / 6 / 6 / 8 |
| Heat wave shield, Palmetto 05 jersey, hip pack | Found in town | Same | Found |
| Board finishes (5) | Buy 8 each | Buy, choose one active finish | 8 / 8 / 10 / 10 / 12 |
| Mudskipper | 1 bell or 6 credits | Same (progression gate) | 12 credits or 1 bell |
| Planks / repairs | 4 credits per plank | Same | 4 |
| Inflatable Orca / Gator | Race wins | Show in shop as LOCKED with requirement | Race wins |

This turns 27 free options into a 6-piece starter outfit (wetsuit, separates, Flare vest, Night suit, Olive leggings, plus Off/None) and about 20 purchasable cosmetics, giving credits a real purpose.

**Migration rules.**
- Imported or existing towns: grant ownership of every option the saved closet currently wears, plus any option the old rules treated as free that the player had selected. Never take away something equipped.
- Add an explicit owned mask per slot (see 3.4). On migration, set bits for: vest 0, any vest 1–5 (grandfathered for existing saves only), the saved top, leggings, eyewear and piercing, plus earned bits derived from home/album/finds.
- Show a one-time notice when a town is imported: "Continued from Build 11 — your town and gear were carried over." Offer "Start fresh" which resets both Town and Closet.

### 3.2 Visual shop UI architecture (C++ / D3D11)

**Entry points.** Shop counters (buy/sell/return), Mae's gear (wardrobe, now "Locker"), and a new "Shop" tab reachable from pause. Counters keep their keeper and 3D backdrop; the right side becomes the card shop.

**Layout (1600×900 safe frame).**
- Top bar: shop name and keeper on the left; currency HUD on the right with three icon chips: credits, brass, planks (drawn with oval/triangle/rect primitives plus numbers).
- Category tabs under the top bar: **Featured · Vests · Tops · Legs · Eyewear · Piercings · Board · Supplies · Earned**. LB/RB (or Q/E) switch tabs.
- Card grid: 4 columns × 2 rows of 220×250 cards on the left two-thirds. Each card: preview swatch on top, name, state badge bottom-left, price bottom-right.
- Detail panel on the right third: large live 3D preview of Mae (reuse fittingRoom, fitting_room.inl 4–44, Stage::Wardrobe) or the board wearing the highlighted item, name, one-line description, requirement if locked, and the action prompt.
- Footer: button legend — A Buy / Equip, X Preview on rider, Y Sell brass (at counters), LB/RB Tabs, B Back.

**Card previews without new art pipeline.**
- Clothing cards: render the live rider in the fitting-room preview once per item into a small offscreen SurfaceTarget (render.h 42–47) with a cropped camera, cache as a thumbnail. Fallback for Build 13 phase 1: a flat color swatch using the existing palette tables (vests[], bottoms[], tops[], outfits.inl 12–28) plus a simple garment silhouette from rect/triangle/oval.
- Board finishes: a deck silhouette with the stripe colors from rider.cpp 28–29.
- Supplies: plank stack and bell icons from primitives.

**State badges (single vocabulary everywhere).**

| Badge | Meaning | Visual |
|---|---|---|
| LOCKED | Cannot be bought yet; earned or found item | Dimmed card (alpha .45), padlock glyph, requirement line ("Return Kit's guitar") |
| BUY · 12 | Purchasable, affordable | Full-color card, price chip in sun yellow |
| BUY · 12 (short) | Purchasable, not enough credits | Price chip in muted tone, "Need 4 more" in detail panel |
| OWNED | Owned, not worn | Check glyph, neutral badge |
| EQUIPPED | Owned and worn | Filled badge with accent outline, "EQUIPPED" |
| SOLD OUT / DONE | One-time supply or repair complete | Grey badge |

Focus is shown by a thick outline and slight scale, separate from state, so focus never hides the badge.

**Gamepad-first navigation.**
- Left stick / D-pad: move in the grid (wrap within row optional; clamp recommended).
- LB/RB: previous/next tab.
- A: context action — BUY on purchasable, EQUIP on owned, nothing (with a shake and requirement) on locked.
- X: preview on the rider without buying.
- Y: toggle "Owned only" filter.
- B: back.
- Left/right no longer swaps pages; the crew becomes a "Crew" tab.

**Purchase / equip flow.**
- Single press to buy, with a 3-second Undo prompt instead of double-press confirm (keep double-press only for selling brass if desired).
- On buy: card flips to OWNED then EQUIPPED if auto-equip is on, price chip animates, currency HUD counts down, keeper line confirms, short sound (sound.cpp already plays a register tick on receipts, sound.cpp 57–61).
- On equip: badge moves from the previously equipped card to the new one instantly; preview updates.
- Failures show inline on the card ("Need 4 more credits"), not in a distant panel.

**Locker (Mae's gear) alignment.** Replace the text rows with the same card grid and badges, filtered to owned + locked earnables. Remove the try-on side effect that changes the saved jacket while browsing (play.cpp 709–711); preview must never write to the closet. Replace "In locker" with "Hidden by wetsuit".

### 3.3 Economy and pricing rebalance

Goals: give credits a purpose, reward play beyond brass, and keep the Mudskipper a meaningful gate.

**Proposed prices (credits).**

| Item | Price |
|---|---|
| Vest colors (5) | 10, 10, 14, 14, 18 |
| Tops (3) | 6, 6, 12 |
| Leggings (5) | 5 each |
| Eyewear (3) | 6 each |
| Piercings (4) | 4, 6, 6, 8 |
| Board finishes (5) | 8, 8, 10, 10, 12 |
| Plank | 4 |
| Mudskipper | 12 (or 1 bell) |

Total cosmetic + finish + repair + wheels sink ≈ 12+10+14+14+18 + 24 + 25 + 18 + 24 + 48 + 20 + 12 = 237 credits.

**Proposed sources.**
- Keep brass at 6 credits per bell.
- Tricks: banked line pays credits = floor(line score / 50), capped at 6 per bank, once per line (skill income).
- Missions: each favor (delivery, ride, return) pays 4 credits.
- Finds (shield, jersey, pack): 3 credits each.
- First-time repair of a counter: 5 credits back as a thank-you.

Estimated income across a full town: 84 (brass) + ~40 (tricks) + ~60 (15 favors × 4) + 9 (finds) + 25 (repairs) ≈ 218. That puts full completion slightly under the full catalog, so the player chooses, and an early player can afford a first vest after one or two bells plus a mission.

Because Town::valid enforces the closed conservation equation (neighbours.inl 50–53), any new source or sink must extend that equation, and the ledger version must bump (ledger.inl 5, version=12) with migration.

### 3.4 File-by-file C++ implementation plan

1. **ride.h — Town (301–335).** Add ownership masks:
   struct Wardrobe { unsigned vests=1u<<0; unsigned tops=1u<<0; unsigned legs=1u<<0; unsigned shades=1u<<0; unsigned piercings=1u<<0; unsigned activeFinish=0; };
   Add Town::closetOwned (or store per profile in Settings beside Closet). Add earnedCredits tracking if new sources are added, to keep valid() exact. Bump ledger version to 13 and add a v12 reader path in ledger.inl 17–57.
2. **wardrobe.h.** Replace kitOwned (45–47): id<6 becomes owned-mask lookup; keep earned rules for 6–9. Add slotOwned(town, slot, value) covering Base, Shirt, Bottom, Shades, Piercing. starters[] stays; starter masks own only index 0 of each slot. Closet::worn (96–102) must also fall back to starter when the chosen top/bottom/shades/piercing is not owned.
3. **neighbours.inl.** Town::trade (55–79): add Deal::BuyItem path or a new Town::buyItem(slot,id,price) that checks ownership, credits and writes the mask. Update Town::valid conservation (50–53) for new income and cosmetic spend. Finish purchase sets ownership; add Town::equipFinish.
4. **journey.inl.** Mudskipper price 6 → 12 (26–30), keep bell trade.
5. **New shop_catalog.h.** Static table: struct ShopItem { Category cat; int slot; int value; const char* name; int price; Unlock unlock; const char* requirement; Color swatch; }; plus stateOf(item, town, closet) returning Locked/Buy/Owned/Equipped/Short.
6. **New shop_cards.inl.** drawShopGrid, drawCard, drawBadge, drawTabs, drawCurrencyHud using DrawTextAtlas rect/line/oval/triangle/text. Detail panel calls the fitting-room preview with the highlighted item applied to a display copy.
7. **station.inl 172–243.** Route Page::Counter to the new grid; keep letterhead and keeper reply strip. Remove the text row loop (191–201) and the mixed price tokens (186–187).
8. **market.inl.** Convert crew offers into a "Crew" tab of cards with the same badges (Mudskipper card shows BUY / OWNED / LOCKED).
9. **fitting_room.inl 45–134.** Replace text rows with the card grid in Locker mode; fix "In locker" wording (94–95); show EQUIPPED on the worn card.
10. **play.cpp 655–735.** Grid navigation (row/column), LB/RB tab switching, single-press buy with undo, remove left/right page swap (727–729). Remove try-on write side effect (709–711) so browsing never changes the saved look.
11. **play.h 242–252.** Menu gains column, tab, filter, undoTimer fields.
12. **ledger.inl 96–117, 329–339.** Session::transact handles item purchases; arrive() opens the tab relevant to context (Return card focused if carrying the owner's item) instead of jumping to the crew row.
13. **first_visit.inl 39–85 / ledger.inl 86–95.** Migration grants; import notice; fresh town also resets closet to starters.
14. **rider.cpp 20–29.** Draw only the active finish instead of every owned stripe.
15. **Tests.** Update tests/closet_checks.inl 93–103 (vests 1–5 no longer free on fresh profiles; keep grandfathering case for migrated saves). Add tests/commerce_thirteen.inl: fresh owned set equals starters; buy debits and sets OWNED; equip moves EQUIPPED; locked earned items cannot be bought; conservation holds with new sources; migration preserves equipped legacy items.

**Suggested order.** Data + ownership (1–3) → catalog + state (5) → grid UI (6–9) → input (10–12) → migration (13) → render finish (14) → tests (15).

---

## 4. Summary of root causes

1. kitOwned treats vest colors 0–5 as owned on every town (wardrobe.h 45–47).
2. All tops, leggings, eyewear, piercings and both base outfits are free; only 7 items are earnable.
3. Imported earlier towns and settings carry gear, credits, finishes and the closet into Build 12 silently (first_visit.inl 60–85); fresh town keeps the closet (ledger.inl 86–95).
4. No EQUIPPED label; locked vests preview while the saved jacket changes underneath (play.cpp 709–711); "In locker" means both hidden and found.
5. Nine-plus status words across three text menus; unavailable rows only dim; reasons appear in a distant reply strip.
6. Shop is a command list with delta prices, double-press confirm, left/right page swaps, and context-dependent default rows.
7. Economy has one income source (brass) and ~66 credits of sinks against ~84 of supply, with cosmetics free.

## 5. Top recommendations

1. Make only the starter outfit owned on a fresh profile; grandfather existing saves.
2. One card-grid shop with LOCKED / BUY / OWNED / EQUIPPED badges, category tabs, currency HUD and live preview.
3. Put cosmetics on sale for credits and add modest credit income from tricks, favors and finds.
4. Single-press purchase with undo; inline failure reasons; remove left/right page switching.
5. Notice and fresh-start option when importing an earlier town; reset closet with a fresh town.
