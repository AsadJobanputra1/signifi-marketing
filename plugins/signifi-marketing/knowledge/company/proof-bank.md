# Proof bank

The only numbers and claims any document may use. Each one carries its caveat. Harry approves any new number before it is published (`company/product.md`).

Status: **Confirmed** (safe to publish with caveat) · **Internal** (sales conversations only) · **Open** (do not publish yet).

## Company

| Claim | Caveat | Source | Status |
|---|---|---|---|
| Global company with a Canadian HQ; established 2005 (20+ years); Signifi designs, builds, installs and services its own systems in-house | — | Asad, 15 Dec 2026 (Refrigerated BOPIS Locker guide P5); year corrected from 2002 to 2005 by Asad, 15 Dec 2026 | Confirmed |
| Service scope: Signifi handles site review, white-glove delivery, installation, integration, staff training, service and remote support, all in-house with no third parties. The program is co-designed and co-planned with the customer's store operations team | Don't publish install, training or go-live times. 24/7 support and the service-depot count are not confirmed | Asad, 15 Dec 2026 (Refrigerated BOPIS Locker guide P9) | Confirmed |
| Signifi patents: US 10,968,681 (smart locker system); US 11,875,628 (automatic asset management system); CA 3,186,806 (automatic bulk material dispensing system), all granted to Signifi Solutions Inc. | Say "Signifi patents in smart lockers, asset management and automated dispensing", with numbers where space allows. Never "patent pending". Never say or imply the cooling or the double-sided design is patented | Google Patents; Asad, 15 Dec 2026 (guide P6) | Confirmed |

## Customer results (Lowe's; public label "a major North American home-improvement retailer")

| Claim | Caveat that must travel with it | Source | Status |
|---|---|---|---|
| 0.75% possible device loss (0.63% at 90+ days); 27 of 3,616 devices enrolled 30+ days | Cumulative since enrollment (Dec 2025–Nov 2026), never annual. Retail benchmark 14–20% is annual (Zebra, 2023) | Pilot results report, 11 Nov 2026 | Confirmed |
| 10,879 devices managed; 351,402 returns, each tied to an associate ID | — | Same | Confirmed |
| 15,035 not-working returns (4.3%) held for a manager; 5,458 devices (50%) flagged at least once; 1,007 devices failed 5+ times | — | Same | Confirmed |
| 94% of devices quiet 30+ days confirmed in store custody | — | Same | Confirmed |
| $20K–$29K per locker per year in lost devices avoided | A model (customer device cost × benchmark), not measured | Pilot ROI analysis | Confirmed, label as estimate |
| 3–6 manager hours a week saved | One store manager's report, not an average | Same | Confirmed, label as one manager |
| 200+ stores live; rollout planned to 1,700 | Device and return stats come from the Nov 2026 report | User, 8 Dec 2026 | Confirmed |

## Customer results: Refrigerated BOPIS Locker (public label "a Canadian grocer")

Use only in Refrigerated BOPIS Locker material; never cross-line. Full rules: `product-lines/refrigerated-bopis-locker/messaging-guide.md`.

| Claim | Caveat that must travel with it | Source | Status |
|---|---|---|---|
| Driver wait fell from 30+ minutes to under 6 (about 80% less) | "A Canadian grocer" only. Signifi's measured figure | Signifi account team, 14 Dec 2026 (guide P1) | Confirmed (Harry, Dec 2026) |
| Driver wait cut by "nearly half"; most orders ready on arrival | "A Canadian grocer" only. The grocer's own average across its first pilot stores, not Signifi's measurement. Use P1 or this per piece; if both, say what each measures | The grocer's published pilot, May 2026 (guide P2) | Confirmed (Harry, Dec 2026) |
| Staff found loading the lockers much easier than staging orders in carts (qualitative) | "A Canadian grocer" only. Anecdote from the account team, no number; never quantify it | Asad, 15 Dec 2026 (guide P10) | Anecdote |

## Product

| Claim | Caveat | Status |
|---|---|---|
| 96 devices in about 14 sq ft, dual-sided (~7 devices per sq ft); 64- and 96-door configurations | Name the configuration when quoting | Confirmed by user 8 Dec 2026 — but see conflict 1 |
| Works with Zebra docking cradles or direct charging (USB-C, AC); any device make | — | Confirmed |
| Zebra partner | Use the official partner badge from Zebra's partner portal only; text badge until then | Confirmed; logo file and tier open |
| SignifiVISION; AI-powered Vision Insight, live and demo-ready | Keep AI claims specific and demonstrable | Confirmed |
| SignifiVISION™ for the Refrigerated BOPIS Locker: live temperature, humidity, locker, door and order status; time-stamped load and pickup per order; door-fault alerts; cross-store reports; trends and forecasts from transactions; encryption; data residency; enterprise integration and APIs | No cameras; an order record, never staff tracking. Don't claim temperature alerts. Asad, 15 Dec 2026 (guide P8) | Confirmed |
| Slot sensors and a latch log of every door opening; every checkout tied to a person | — | Confirmed |
| SOC 2 compliant | Type to confirm (see conflict 2) | Confirmed |
| FedRAMP 20x Class C (Moderate level) in progress | Never say certified or compliant until granted; target date to confirm | Open |
| ServiceNow/ITSM, MDM, SSO integrations live; REST API | — | Confirmed |
| Same-day install; remote monitoring; field technicians across North America | Don't overclaim day-two break-fix (`company/product.md`) | Confirmed |
| ~90% of incidents fixed remotely | From an old deck | Open, do not use |

## Competitive claims (public: compare to "one-device-per-door cabled lockers"; name Arc only in sales conversations)

| Claim | Proof required before use | Status |
|---|---|---|
| Lower cost for the same number of devices | Competing quotes on file, like for like | Internal until quote file exists |
| Smaller: a door, a cable and more wall per device for cabled lockers | Our spec; never publish a competitor's dimensions | Confirmed as worded |
| Far more intelligence | Live demo | Confirmed as worded |

## Open conflicts (the manager raises these until resolved)

1. **Footprint.** Agreed 8 Dec: 96 devices in ~14 sq ft (~7 devices per sq ft). The HD Locker messaging guide (`product-lines/hd-locker/messaging-guide.md`, the canonical copy) says the opposite way round: "96 devices in 7 sq ft everywhere", "roughly 14 devices per sq ft", and asks to confirm whether 7 sq ft is floor area alone. The brand design system (`brand/README.md`) says "96 Devices, 7 sq. ft. Floor Area". `company/product.md` says ~100 devices in ~6 sq ft vs ~11 sq ft for a leading competitor. Decide one public figure.
2. **SOC 2 type.** `company/product.md` says signifi.com claims SOC 2 Type II. The messaging guide marks SOC 2 and FedRAMP wording "To confirm" (report type and level). Confirm, then say "SOC 2 Type II".
3. **Stores live.** `company/product.md` and older drafts say 170; current figure is 200+.
4. **Cost of the problem at Lowe's.** `company/product.md`: $20–22M a year across 1,600 stores (customer-reported, labour excluded). Earlier internal estimate: ~$24M (7 devices × $2,000 × 1,700). Pick one, labelled.
5. **Deck proof headline.** The live deck's proof slide was edited to "under 5%"; the measured figure is 0.75% cumulative. Confirm the intended wording.
6. **"Revolutionary".** The brand system bans it; the positioning guide allowed it only beside the 96/14 number. Brand system wins unless the user decides otherwise.
7. **Best Buy.** signifi.com shows a Best Buy logo; Arc reportedly won Best Buy (unconfirmed). Check before any Best Buy mention.
8. **Manager hours.** This bank: 3–6 hours a week (one store manager). The messaging guide's positioning canvas says "4–6 hours a week" and multiplies it across managers and stores. Use 3–6 until the user decides.
9. **"Over 50%" re-order cost.** The messaging guide's positioning canvas says "Reduce annual device re-order cost by over 50%". No source in this bank. Do not use until sourced.
