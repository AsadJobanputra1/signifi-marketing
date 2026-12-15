# Signifi Refrigerated BOPIS Locker messaging guide: appendix
> Version 2026-12-15, in line with `messaging-guide.md` (approved 2026-12-15). Internal working detail behind the guide. Nothing here is public unless the guide's proof bank and Guidelines allow it; where the two differ, the guide wins. The customer is "a Canadian grocer" everywhere; competitors are never named.

## A. Product facts
| Item | Status | Detail |
| --- | --- | --- |
| Temperature zones | Confirmed | Ambient, refrigerated and frozen in one unit; one QR code, barcode or PIN opens every compartment in an order, across zones |
| Temperature ranges | Not published | Never quote a range per zone (guide, Guidelines) |
| Heated | Option, not a feature | "An engineered option, subject to validation" (deck slide 14), and only to show that the whole basket fits one order. Not part of the grocery pilot |
| Configuration | Confirmed | Compartment count and sizes designed per store, to the space available |
| Placement | Confirmed | Indoor grocery stores only. Never outdoor or unattended sites |
| Loading | Decided (Asad, 15 Dec 2026) | Doors on both sides: staff load each compartment through its own door from the back; drivers and customers collect from the front (deck slides 13, 15). Single-sided units where a wall opening isn't practical. Never "no doors", "refrigerated room" or "always open to the cold" |
| Cooling and ice | Decided (Asad, 15 Dec 2026) | Ice is a real issue for any refrigerated locker that opens all day. Signifi engineered the cooling for exactly this use (doors opening all day, on both sides); it removes humidity as well as heat, and the design has been refined through real-world installs. Never "ice-free", "never ices" or "patented cooling" |
| Patents | Confirmed (guide P6) | US 10,968,681 (smart locker system); US 11,875,628 (automatic asset management system); CA 3,186,806 (automatic bulk material dispensing system). Never "patent pending"; never imply the cooling or the double-sided design is patented |
| SignifiVISION™ | Confirmed (guide P8) | Live temperature, humidity, locker, door and order status; time-stamped load and pickup per order; door-fault alerts; cross-store reports; trends and forecasts; encryption, data residency, enterprise integration and APIs. Holds the ready message until the last bag is scanned, sends the code, records pickup and releases compartments. No cameras; never staff tracking; don't claim temperature alerts |
| Delivery apps | Decided (Asad, 15 Dec 2026) | "Works with" or "compatible with" drivers from Instacart, Uber Eats and DoorDash. Never "integrated with": integration depends on each customer's setup |
| Service | Confirmed (guide P9) | Site review, white-glove delivery, install, integration, staff training, service and remote support, all in-house with no third parties; program co-designed and co-planned with store operations (guide P5, P9). The deck's 54 Canadian service depots and 24/7 support are not in the proof bank: don't publish |
| Uniqueness | Internal | Double-sided refrigerated design believed unique; the main competitor is one-sided (call). Never "unique" in public |

## B. Where the grocer loses money (14 Dec call)
1. Staff pushing carts out through rain, snow and cold: labor per order.
2. Food spoilage between staging and the car.
3. The wrong order going to the wrong person.
4. Orders cancelled when drivers don't show.
5. Orders left behind.
6. Staged carts and totes taking up back-room and floor space.
7. Missed delivery promises (for example, "home delivery within two hours"), worst at the morning and evening peaks.

Today's alternative everywhere without lockers: orders staged in shopping carts or totes in the back, then run out by staff.

## C. Why now
- **Online grocery keeps growing, and delivery leads it** (guide P3, P4; US data). The person collecting is increasingly a driver.
- **The current setup loses money in stores today** (section B), and it breaks hardest at the peaks, when drivers queue in the lot.
- **Refrigerated lockers have a bad name for ice.** Acknowledge it, and answer with cooling engineered for doors that open all day (section A).
- **Delivery-app leverage:** say only that faster pickup and dependable service levels win a bigger share of delivery orders. Never say apps give better terms, placement or more orders to grocers with lockers.

## D. Walkthrough ROI worksheet: the three money levers
The guide's pillar "Labor saved, revenue won" and its Cost objection point here. The grocer supplies every input; Signifi supplies only its installed-cost quote. No defaults are pre-filled, and no dollar figure leaves the walkthrough: published copy never carries a saving, payback period or price.

**Inputs (per store; the grocer's values)**
| # | Input | Notes |
| --- | --- | --- |
| I1 | Online orders per day | From the walkthrough pre-read |
| I2 | Delivery orders per day | Subset of I1 |
| I3 | Staff minutes per order today (staging and run-out) | Time one peak before the walkthrough |
| I4 | Staff minutes per order with lockers (scan and load) | Grocer's estimate until measured |
| I5 | Loaded hourly wage | |
| I6 | Missed delivery promises today (% of orders) | Against the grocer's own promise |
| I7 | Missed promises with lockers (%) | Grocer's estimate |
| I8 | Cost per missed promise | Refund or credit, cancelled-order margin (A2) |
| I9 | Gross margin per order | |
| I10 | Repeat-order lift from on-time delivery (% of orders) | Grocer's estimate (A3) |
| I11 | Extra delivery orders won by faster, dependable pickup (% of I2) | Grocer's estimate (A4) |
| I12 | Operating days a year | |
| I13 | Installed cost per store; annual service and power | Signifi quote, walkthrough only |

**The three levers (per store, a year)**
| Lever | Formula |
| --- | --- |
| 1. Labor per order | I1 × (I3 − I4) ÷ 60 × I5 × A1 × I12 |
| 2. Revenue kept through on-time delivery and repeat customers | I1 × I12 × [(I6 − I7) × I8 + I10 × I9] |
| 3. Share of a growing market | I2 × I11 × I9 × I12 |

Net = lever 1 + lever 2 + lever 3 − annual service and power (I13). Payback = installed cost (I13) ÷ net, shown only in the walkthrough, for each case below.
Capacity check: compartments needed at peak ≈ orders in the busiest hour × compartments per order ÷ turns per hour (all from the grocer and the site review).

**Assumptions (the grocer chooses and labels each)**
- **A1 Hours cut vs hours freed.** Only minutes that become fewer paid hours, less overtime or an avoided hire are cash. Minutes redeployed to the floor are a benefit, not a saving.
- **A2 Cost per missed promise.** Refund or delivery credit, cancelled-order margin, or both. State which.
- **A3 Repeat lift.** The grocer's own retention data, or leave lever 2's second term at zero.
- **A4 Share gain.** The grocer's own estimate. Market growth (P3, P4) is context, not an input.

**Low / base / high (rules, not numbers)**
| Case | Lever 1 | Lever 2 | Lever 3 | Use |
| --- | --- | --- | --- | --- |
| Low | Overtime and avoided hires only | Excluded | Excluded | What finance will defend |
| Base | Grocer's own A1 | Refunds and credits only | Excluded | Lead case |
| High | All saved minutes | Plus repeat lift | Included | Upside; never lead with it |

Show all three; never a single point. Not on the sheet: driver minutes saved (they accrue to the delivery partner; driver story only); errors, orders left behind, spoilage and space, unless the grocer has its own rates.

## E. Pickup workflow (deck slides 10, 13, 16)
1. **Order.** The shopper orders online and chooses pickup or delivery and a window.
2. **Pick and pack.** A picker scans each item and packs bags by temperature zone.
3. **Load.** Staff scan each bag and load it through its compartment's own back door. Each scan links the bag to the order.
4. **Ready.** When the last bag is confirmed, SignifiVISION™ updates the grocer's system and sends a code to the shopper or, for delivery, to the driver through the grocer's delivery setup. If a bag is missing, the ready message is held and staff are prompted.
5. **Collect.** The shopper or driver scans the code at the front; one scan opens every compartment for the order.
6. **Close.** The system records pickup and releases the compartments. A failed code, a bag left behind or an expired window goes to staff.

Capacity (slide 17): load the first window before the morning rush within approved holding times; add time-sensitive items closer to pickup; reassign released compartments; track refrigerated and frozen capacity separately.

## F. Internal numbers (never public)
| # | Number | Source | Use |
| --- | --- | --- | --- |
| F1 | Internal: staff cart-out 8–9 min vs about 3 min with lockers | Henry Hey, call 14 Dec 2026 | A reference for I3 and I4 in conversation; never a worksheet default |
| F2 | Internal: up to 30 drivers waiting at a peak | Henry Hey, call | Sizing and scene-setting in conversation only |
| F3 | Internal: ~$250k a year per store; ~1-year payback | Shamira Jaffer and Henry Hey, call; P&L pending | Conversation only; never in copy |
| F4 | Internal: the grocer plans 10+ sites across Canada in 2027 | Deck slide 20 | Context only; a plan, not a result |

Open questions on these numbers are tracked in the project's `status.md` in the work folder.

Do not use: the deck's "1 minute instead of 10–15" (an illustration); DoorDash's under-2-minute avoidable-wait guidance (a restaurant benchmark); the national BOPIS track record or HD Locker figures (no cross-line proof).

## G. Competition (internal)
- Public contrast only: "a staffed pickup counter" and "conventional refrigerated lockers".
- The main competitor is one-sided (48 doors on one side). A space comparison drawing is in progress. Never publish its name or dimensions.

## H. Call digest: 14 Dec 2026 (Henry Hey, Parm Dhillon, Shamira Jaffer, Asad)
Transcript: `knowledge/sources/refrigerated-locker-call-2026-12-14.md` (internal: names the customer).
| Question | Answer |
| --- | --- |
| What do delivery partners gain? | "Stops per paid hour". Drivers used to call in and wait 30+ minutes; now they scan and go in under 6 (P1) |
| Where does the grocer save? | Labor pushing carts through the weather; spoilage; wrong orders; no-show cancellations; orders left behind; staged-cart space; missed promises |
| Can we name the customer? | No, not without express written consent. "A Canadian grocer" only; Harry confirmed P1 and P2 on that basis |
| What drives ROI? | Linear in labor savings per order and missed delivery promises |
| Whose promise? | The grocer's own promise to its customer (for example, home delivery within two hours), not the delivery app's |
| Who collects? | Any: own delivery, any delivery app's driver, or the customer |
| Why now / CTA? | Consumer behaviour has changed; the current setup causes loss. No free pilots: "let us walk you through your pickup flow" |
| Main stakeholder? | Product manager or VP for online delivery |
| Style? | "Here's what the problem is. Here's what we're fixing." Less copy, no repetition |

## I. Segments
- **In scope:** grocery retail, in-store, indoor. Collectors: the grocer's own delivery, delivery-app drivers, customers.
- **Parked:** student housing; outdoor or off-site sites; non-grocery BOPIS.

## J. Research
- Brick Meets Click (3Q26 eGrocery release) and Progressive Grocer, Oct 2026: guide P3 and P4.
- Canadian Grocer GroceryIQ, Feb 2026: 40% of Canadian shoppers highly satisfied with online grocery, down from 50%. Not verified and not in the proof bank: don't use.
- Grocery BOPIS deck (Dec 2026): `knowledge/sources/grocery-bopis-deck.md`.
