# ARC (Asset Recharge Center) by ChargeItSpot - Product research
Research date: 2026-12-08. Dates in [brackets] are the source's publication date. Tools: WebFetch/WebSearch. Items marked UNCONFIRMED were not found on a page I opened.

## Summary
- Product: floor-standing smart-locker kiosk plus cloud Client Portal for company-owned handhelds. Flagship is 48 lockers on one 17" touchscreen (base unit plus 24-locker expansion units). A taller-locker model launched Mar 2026. One device per locker (UNCONFIRMED, inferred). No dimensions, weight, price or contract terms are published; they sit behind a gated "Configurations Sheet".
- Core logic: badge scan opens the locker holding the most-charged device; return is confirmed and charging begins; managers get alerts and reports on overdue, missing, damaged and issue-prone devices. The patent family describes lock plus charging controller and presence detection. ARC does not claim AI. It says "rule-based logic".
- Integrations are claimed only in general terms (company logins, badges, MDM, payroll, ticketing, task tracking, HR roster). No SSO, AD, API or BI detail is published, and no SOC 2 or other certification claim was found.
- Service: 24/7 remote monitoring, local technicians, North America-based support team, ARC-run delivery and installation, English/French/Spanish kiosk. Business model is kiosk plus software sold to clients (Kiosk Marketplace, Mar 2024). Subscription terms UNCONFIRMED.
- ROI headlines are all vendor- or client-reported with no baselines, methodology or sample sizes. They are also inconsistent across ARC's own pages (shrink: 29%->2%, 93%, "nearly 95%", ~25%->1%, 63% at ShipBob). Most of your specific figures (RMA, breakage, lifespan, 2,400->1,160 hrs, 540->72, 64%->82%) were not found in any page I could open; they likely come from the gated case-study PDF, which exceeded the fetch size limit. No independent reviews or complaints found.

## 1. Hardware
- Configuration (flagship): 48 lockers, arranged 4 columns of 12; one Base Unit with 17" touchscreen plus one or two 24-locker Expansion Units; one touchscreen supports up to 48 lockers. Early version was 8-locker. [chargeitspot.com Dec 20, 2022 "Iterative Process"; Jul 12, 2022 "Award-Winning Design"; Inquirer Apr 29, 2023 says Sam's Club ordered "48-unit" ARCs].
- Search summary said sizes of 24 / 48 / 96 lockers and "7.5 to 15 ft wide, 6 ft tall, 14 in deep". I could not open the source of those figures, so UNCONFIRMED. Overall width, depth, height, footprint and weight: NOT published on pages I opened (several pages checked explicitly: no dimensions).
- Taller lockers: "Tall locker kiosk" launched at NRF 2026; larger locker sizes for Zebra MC9300, Datalogic Skorpio X5, Honeywell IH40 RFID sled; compact lockers for small handhelds. No numeric dimensions or door counts. [experiencearc.com Mar 11, 2026].
- Materials: heavy-gauge steel lockers; sheet metal with perforations for airflow; acrylic window per locker (lets Wi-Fi reach devices and shows if a device is inside); status LEDs; angled roof to prevent liquid pooling; rubber gasketing. [newequipment.com Feb 23, 2022; chargeitspot.com Jul 12 and Dec 20, 2022; ventilation post Jun 29, 2026].
- Controlled ventilation: plenum "beret" on top, MERV 13 filter, fan pushes filtered air out through lockers, positive pressure for dust protection; field-tested at a distribution center. [experiencearc.com Jun 29, 2026].
- Kiosk features: built-in security camera, RFID and barcode scanner for auth, charging cables included in each locker (cable-per-locker). [newequipment.com Feb 23, 2022].
- Charging method: "proprietary/patented charging technology" in each locker; confirms device returned and charging; releases the most-charged device; flags broken ports/failing batteries. [experiencearc.com/about; Walmart release Apr 19, 2023; Journey post Oct 3, 2025 says "patented charging technology"]. No charging rates, wattage or connector specs published. Journey post says "increased power delivery" added Jun 2023.
- Patent family (assignee ChargeItSpot LLC): US 12,322,986 B2 (granted Jun 3, 2025; filed Feb 18, 2022; 19 claims; CIP of US 11,258,282). Spec describes door locked while charging, camera photo-verification, control board tracking locker use, charging profile found by offering profiles until the device accepts one. Claim text only partly read. These are the consumer-station spec and may predate ARC specifics. Careers page cites "8 patents". [patentsgazette.uspto.gov; patents.google.com/patent/US11258282 (first 100k of 541k chars read)].
- Connectivity: Kiosk-to-cloud in the patent spec is 4G LTE/3G or WAN/LAN, kiosk initiates (polls) the server, local data lets retrievals work during outages, optional UPS 45 min [patent US11258282, consumer-station spec; applicability to ARC UNCONFIRMED]. For ARC itself, devices in lockers need Wi-Fi coverage for OTA updates; "Designed for Wi-Fi penetration" [chargeitspot.com Dec 20, 2022; experiencearc.com/about]. Install includes "verify connectivity for all units"; uplink type (cellular/Ethernet/Wi-Fi) UNCONFIRMED. [experiencearc.com Jul 15, 2026].
- Mounting/power: not specified (site survey covers placement, power and connectivity). Floor-standing implied by images only; UNCONFIRMED.
- Supported devices: Zebra, Honeywell, Apple, Verifone (about page); phones, scanners, tablets, RFID sleds. Not a general laptop locker.

## 2. Software
- Client Portal (web): users, Badge IDs, Device IDs; activate/deactivate; overrides; register kiosks and devices; multi-location visibility; fleet to location to device drill-down; role-based views (manager vs enterprise). [experiencearc.com Dec 12, 2025 and Nov 3, 2026].
- Reports named: Device Status and Utilization (in use/idle/overdue/missing/returned, peak pickup/return trends); Device Issue Trends (recurring problems, employee-reported issues); Fleet Inventory and Shrinkage (shrink, overstock, unused devices, load balancing); "red locker" counts and device issues. A "device minimum report" and "atypical behavior report" were NOT found by name (UNCONFIRMED).
- Alerts: unreturned and damaged devices; automatic escalation of faulty devices to supervisor/IT; on-kiosk issue reporting (cracked screen, low battery) [Kiosk Marketplace Mar 6, 2024].
- Rules: must return at end of shift or cannot check out next shift; optional return-to-same-kiosk-group restriction; one device at a time; broken devices held unless manager clears; audit trail. [Nov 3, 2026; Jan 22, 2026; Mar 4, 2022].
- Location Scorecard 0-10 over prior 30 days; penalties for lost, overdue, late locker task response (>24h), manager-removed devices not returned in 72h, cross-user returns; no formula published. [Jun 29, 2026].
- Languages: kiosk English, French, Spanish; portal Spanish added Jan 22, 2026.
- OTA: "over-the-air software updates to devices" (about page). Future MDM integration for remote diagnostics was stated as a plan in Dec 2022.
- AI claims: none. Acadia release uses "advanced logic", "rule-based logic", "operational intelligence" [Sep 9, 2026]. ARC blog post on AI is about an employee's views on AI coding (Business Insider, Jun 2025) not the product.

## 3. Integrations
- Claimed (generic, no vendor names): "company logins, employee badges, MDM tools; payroll, ticketing, task tracking" [experiencearc.com/about, undated]. HR roster integration and data export "across business systems" [Dec 12, 2025; the page suggests routing alerts to ticketing, not that the portal does so natively].
- SSO, Active Directory, specific MDM (Intune, SOTI, etc.), BI, timeclock/payroll vendors, public API: UNCONFIRMED / not published. Search hits for SSO/SOC 2 were for an unrelated company (E-ARC).
- Careers stack hints (not confirmed as ARC prod stack): Wellfound "Senior Platform Engineer" listing for ChargeItSpot (Python, Bash, Azure, GitLab, AWS, Flux, Kubernetes, Terraform) - seen only in search snippet, page returned 410, so UNCONFIRMED. Hardware Test and Validation Engineer: Jira, USB analyzers, oscilloscope, USB charging standards, DC power circuitry, Raspberry Pi/Arduino [chargeitspot.careers-page.com]. 2022 SQA listing mentions web, kiosk and mobile apps (snippet only).

## 4. Service model
- 24/7 remote monitoring and local technician support; multilingual support (languages unspecified); support team North America-based, tiered, ticketing and KB; each locker system has dedicated phone/email; 24/7 phone 800-452-2810. Support claims: 95% first-contact resolution, median call answer 10s, 95% CSAT for 2025; no formal SLA. [experiencearc.com Aug 20, 2026; Nov 3, 2026].
- Install: ARC Operations delivers and installs; flow = site survey, manager training (live virtual), delivery/install, device loading ("Boot-Up Box" with QR codes, posters), go-live; no durations. [Jul 15, 2026]. Logistics partner Brendamour combines delivery and install (Cincinnati) [Kiosk Marketplace Mar 6, 2024].
- Device makers: Zebra, Honeywell, Apple, Verifone, Datalogic (tall-locker post).
- Scale: 600 Sam's Club (national rollout 2023), Walmart Canada 400+ stores (announced Jun 3, 2025), ShipBob all FCs (Apr 15, 2026), Lululemon DCs, Gap, DHL, Hillman listed; "46 states in 2025"; >130M user transactions (Sep 9, 2026). Inquirer (Apr 29, 2023): Sam's ordered 1,202 ARCs.
- Funding: $60M from Acadia Investment Partners, Sep 9, 2026.

## 5. Business model and pricing
- Sold to organizations: "Clients pay for the kiosk and software" [Kiosk Marketplace Mar 6, 2024]. Purchase vs subscription/as-a-service split, price, contract term: not published (Inquirer: price not stated). UNCONFIRMED. Consumer ChargeItSpot was fee-based; legacy kiosk sunset Jan 2025.
- Lead gen form asks locations (1 to 200+) and devices per location (under 10 to 1,000+).

## 6. Claimed ROI / results (all vendor or client-reported)
| Claim | Where / how sourced |
|---|---|
| Shrink 29% -> 2%; >4,500 hrs saved per location per year | Journey post [Oct 3, 2025]; client unnamed; no method |
| Typical shrink 25-30% annually (industry claim) | experiencearc.com/about |
| Shrink 93% reduction; manager time -84%; overstock -75% | Home page; PR Newswire Mar 8, 2024 ("client-reported in case study", no baselines) |
| Shrink 93%, manager time -84%, utilization +21% | "Analysis across ARC deployments", no baselines [Sep 9, 2026] |
| Shrink "nearly 95%", manager time ~85%, utilization >20% | Acadia release [Sep 9, 2026] |
| Device loss ~25% -> 1% | Inquirer Apr 29, 2023, "according to ChargeItSpot" |
| Shrink >20%/yr -> ~1% | Kiosk Marketplace Mar 6, 2024 |
| Comoto: shrink 0% (100%), manager time -97%, swaps -67% (check-in time -82% per Technical.ly snippet) | Blog Mar 4, 2022 / Journey post; early pilot |
| ShipBob pilot: productivity +40%, shrink -63% in month 1, pickup/return time -84%, manager time -97% | MMH Apr 15, 2026 (press release) |
| >1,000 hrs/yr per location manual check-in cost | MMH Mar 30, 2022 |
| "110% better" returns (airline regional manager) | about page testimonial |
| Your list: 30% -> 2% shrink, overstock 30% -> 10%, RMA 10% -> 2%, breakage 6% -> 1%, lifespan 4 -> 5 yrs, associate hours 2,400 -> 1,160, manager hours 540 -> 72, utilization 64% -> 82% | UNCONFIRMED. Not on any page I could open. Likely in the gated case-study PDF (experiencearc.com/wp-content/uploads/2026/03/...UPDATED.pdf, and 2025/11 version), which exceeded the 10MB fetch limit. Only 29% -> 2% and utilization-up claims partially echo. |

## 7. Security / compliance
- No SOC 2, ISO, pen-test or data-residency claims found on any page opened. Only: "built-in fail-safes", locked lockers, camera, RFID/badge auth, audit trail, patent-described offline retrieval. SOC 2 for ARC: UNCONFIRMED (absent).

## 8. Differentiators and visible weaknesses
- Stated: "built specifically for shared enterprise device management, not a locker with tech added on"; intelligent release of most-charged device; 1:1 accountability; patented charging confirms return; enterprise references (Sam's, Walmart Canada). [about page; Journey post].
- Weaknesses (inferences from published facts, not complaints): charging cables inside each locker (cable per locker) and one device per locker limit density; 48 lockers per touchscreen with 12 per column; footprint grows with fleet (up to 48 per base plus expansions); dust/thermal fixes were needed in field (ventilation post) - suggests earlier heat/dust issues; devices must receive Wi-Fi inside lockers; returns confirmed by charging means non-chargeable or non-standard accessories need special handling; no published pricing/SLA/compliance; ROI numbers inconsistent and unsourced. No third-party reviews (G2, Capterra, Reddit, Glassdoor) found.

## Sources
- https://experiencearc.com/arcs-journey-reinventing-device-management-from-innovation-to-enterprise-impact/ [Oct 3, 2025]
- https://experiencearc.com/ and /about/ [undated]
- https://experiencearc.com/blog/ and /press/ [undated listings]
- https://experiencearc.com/introducing-new-taller-lockers-from-arc-expanding-whats-possible-in-device-management/ [Mar 11, 2026]
- https://experiencearc.com/exploring-the-arc-client-portal-a-strategic-value-add-for-enterprise-device-management/ [Dec 12, 2025]
- https://experiencearc.com/arc-upgraded-new-features-smarter-controls-and-better-ways-to-work/ [Jan 22, 2026]
- https://experiencearc.com/the-arc-scorecard-a-guide-to-device-management-performance/ [Jun 29, 2026]
- https://experiencearc.com/the-frontline-technology-problem-hiding-in-plain-sight-and-what-arc-has-built-to-solve-it/ [Sep 9, 2026]
- https://experiencearc.com/innovation-in-action-the-story-behind-arcs-controlled-ventilation-system/ [Jun 29, 2026]
- https://experiencearc.com/what-to-expect-during-an-arc-launch-from-installation-to-adoption/ [Jul 15, 2026]
- https://experiencearc.com/meet-the-arc-support-team/ [Aug 20, 2026]
- https://experiencearc.com/preparing-your-device-fleet-for-holiday-peak-season-with-arc/ [Nov 3, 2026]
- https://experiencearc.com/acadia-investment/ [Sep 9, 2026]
- https://experiencearc.com/walmartcanada/ [Jun 3, 2025]
- https://experiencearc.com/introducing-arc-chargeitspots-new-mobile-device-management-locker-3/ [Mar 4, 2022]
- https://chargeitspot.com/the-iterative-process-of-arc/ [Dec 20, 2022]
- https://chargeitspot.com/arcs-award-winning-design-the-next-generation-of-mobile-device-management/ [Jul 12, 2022]
- https://newequipment.com/home/product/55115671/73132-chargeitspot-introduces-the-arc-mobile-device-management-kiosk-and-software-system [Feb 23, 2022]
- https://www.mmh.com/article/chargeitspot_launches_arc [Mar 30, 2022]
- https://www.mmh.com/article/arc_smart_locker_technology_drives_productivity_gains/ChargeItSpot and https://www.materialhandling247.com/article/arc_smart_locker_technology_drives_productivity_gains [Apr 15, 2026]
- https://www.prnewswire.com/news-releases/chargeitspot-rebrands-to-showcase-device-management-solutions-302084155.html [Mar 8, 2024]
- https://www.kioskmarketplace.com/articles/arc-teams-with-brendamour-to-meet-surging-demand-for-intelligent-locker-solutions/ [Mar 6, 2024]
- https://www.inquirer.com/business/phone-chargers-chargeitspot-hand-held-devices-20230429.html [Apr 29, 2023]
- https://corporate.walmart.com/about/samsclub/news/2023/04/19/sams-club-to-deploy-arc-device-lockers-nationwide [Apr 19, 2023]
- https://patentsgazette.uspto.gov/week22/OG/html/1535-1/US12322986-20250603.html (search snippet only; direct fetch 404 at an earlier attempt) [Jun 3, 2025]
- https://patents.google.com/patent/US11258282 (partial read)
- https://chargeitspot.careers-page.com/jobs/cd5da544-8028-4fda-9473-27aa68acca7e [undated]
- https://experiencearc.com/careers/ [no roles listed]
- Not openable (blocked/oversize): case-study PDFs, wwd.com, chainstoreage.com, technical.ly, wellfound.com.
