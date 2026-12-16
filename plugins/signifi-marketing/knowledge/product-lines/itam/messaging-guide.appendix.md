# Signifi IT Asset Management messaging guide: appendix
> Slug `itam` · Version 2 · 2026-12-16 · Detail behind `messaging-guide.md`. Proof IDs (I1–I13, R1–R3) refer to the guide's proof bank. Sections marked **INTERNAL** never go into customer-facing material.

## A. Santander case detail
| Field | Detail |
| --- | --- |
| Customer | Santander (may be named, with these results; Harry approves the numbers before publishing) |
| Scope | 4 sites; 500–600 users per site; one year |
| Customer goals | Manage peripheral spend with purchasing analytics; reduce end-user downtime and technician time spent on peripheral issues; a better end-user experience |
| Results | All peripheral purchases controlled by pre-set limits (I4); 1,125 hours of employee downtime saved (I1); IT staff saved a further 605 hours (I2); 98% of surveyed users gave 5 stars (I3) |
| Source | Signifi ITAM pre-sales deck (slide 11, Jun 2024); confirmed by the user, 16 Dec 2026 |

How to tell it: it was a **peripherals** program. Lead with the employee hours (I1), then the IT hours (I2), then the 5-star score (I3). Always give the scope with the numbers. Never present the hours as laptop break-fix, loaner or onboarding results: those run on the same lockers and ServiceNow connection, but they are capability, not Santander proof. Don't add I1 and I2 together, and don't convert hours to dollars or per-user minutes in public material.

Rep prep before a CIO meeting: expect "was that laptops?" and "measured or estimated?". Answer the first with "peripherals"; for anything beyond the scope above, ask the account team before the meeting rather than guess.

Not on file (kept out of the guide; see the ITAM project's `status.md` in the work folder): which products Santander uses, survey size and method, how the hours were measured, the dates of the year measured, a quote, logo approval.

## B. ServiceNow connector and workflow detail
**Roles.** ServiceNow records ownership and stays the system of record. Signifi handles the physical handoff through Smart Lockers, Spark vending and TED, connected by SignifiVISION™'s REST APIs.

**The handoff, step by step (signifi.com ITAM page):**
1. A request, incident or onboarding task is raised in ServiceNow.
2. IT loads the device into a locker; the employee gets a collection code.
3. The employee authenticates (badge, PIN, QR or biometrics) and collects.
4. SignifiVISION™ records who took what and when; the ticket is updated.

**Workflows covered:** new-hire provisioning; break-fix loaner swaps and repair drop-offs; laptop returns at offboarding and refresh; peripherals from Spark recorded per employee; remote support at TED with a swap from its built-in lockers. The same API layer connects to BMC Remedy and other ITSM tools.

**The connector (pre-sales deck, slides 18–19):**
- A token and URL endpoint connect ServiceNow and SignifiVISION™; data is kept in sync.
- ServiceNow users manage products, employees, service orders, kiosk inventory and alerts from the ServiceNow UI, so there is less to learn.
- ITSM workflows run from ServiceNow: pre-approve hardware purchases, provide loaner laptops and peripherals, replace hardware.
- ServiceNow itself uses Signifi's lockers and vending with the video service-desk add-on for its internal ITAM/ITSM (I5).

**API layer (all API packages):** REST APIs, webhooks, SSO via SAML 2.0, employee authorization via LDAP or an external API call. The public API library covers inventory, product catalogue, reservations and reporting.

## C. SignifiVISION™ workflows and platform
**Workflows in SignifiVISION™ relevant to ITAM (pre-sales deck, slide 20):**
| Workflow | What happens |
| --- | --- |
| ITSM pickup or drop-off | An ITSM service order releases or receives a device at a locker (3–4 steps) |
| Swap | The employee's item is swapped for one the service desk loaded |
| Pick-up and drop-off for repair | Broken devices are dropped off for IT to collect |
| Loan | Time-limited "rental" of a device, returned to the unit |
| Technician drop-off | A technician's drop-off automatically creates a service order |
| E-waste / ITAD | A cabinet set aside for mass disposal of retired devices |
| Vending against limits | An employee takes peripherals within pre-set limits (8 steps) |
| Co-working | Temporary storage |

Retail BOPIS and retail vend workflows also exist on the platform; they aren't part of the ITAM line.

**Five platform areas (slides 12–14):** product management (SKUs, descriptions, images, pricing, categories); order management (ITSM service orders: break-fix, loan, asset disposal; co-working check-in and check-out); kiosk and locker management (profiles, groups, planogram view, video recordings); user management (admin and support roles, unlimited custom roles, alert subscriptions); reporting (transactions, inventory, item sales, service and pickup orders).

**Data held:** products; transactions (location, date, user, SKU, quantity); service orders (locker, order number, user ID); users (ID, email, badge, supervisor email, budget centre, active, limits).

**Hardware notes:**
- **Spark:** elevator delivery, so assets don't drop from a shelf; durable belts, no coils; touch screen on every model; custom vinyl wrap; cloud management; locker add-on on every model; internal camera for remote support (I8).
- **Smart Lockers:** 15" touch screen; lighted compartments; swap site for larger devices and loaner PCs; staging area for charging and updating devices; several compartment sizes; auto-alerts when a device is deposited or ready; field-replaceable locks and lighting; all repairs from the front; optional power and internet in each compartment.
- **TED:** face-to-face video support with IT, remote diagnostics, replacement, loaners and software upgrades, with access to the Smart Locker and vending modules.
- **Accessibility (ADA, AODA):** optional audio prompts; optional high-contrast, simplified UI; UI in the lower half of the screen; bottom compartments only; a low, accessible screen.
- **Adjacent products on the same web page:** Security Key Dispenser (hardware security keys), HD Smart Lockers, Mini Smart Lockers. Don't use HD Locker proof in ITAM material.

## D. Security detail
Source: pre-sales deck, slides 15–17 (Jun 2024). **Confirm it is current with product** before a rep says it or sends it to a customer's security team (`status.md`). Once confirmed, the badge and network lines can move into the guide's security objection. Whether the SOC 2 Type II report can be shared on request (and which entity it covers: hardware, SignifiVISION™ cloud or both) is not on file: don't promise it.
- **Certifications (I9):** SOC 2 Type II; ISO; ADA and Section 508; hardware IECEE CB Scheme and CE.
- **Badge data:** read at the kiosk and not saved locally; sent over HTTPS; stored server-side in a dedicated, encrypted table.
- **Network:** no open inbound ports; hardened firewall; the locker data network is separate from the kiosk network.
- **Identity:** SSO via SAML 2.0; employee authorization via LDAP or an external API call.
- **Not to claim:** badge tokenization (the deck slide is empty); FedRAMP.

## E. Vendor-comparison questions
From the signifi.com comparison section. Give these to the buyer to ask every vendor, including us; don't publish a named feature table.
1. Do you design and build your own hardware? (Signifi: yes, in-house since 2005, I10.)
2. How does the ServiceNow integration work? (Signifi: a token and URL endpoint, managed from the ServiceNow UI; ServiceNow uses it internally, I5, I12.)
3. Does one platform cover lockers, vending and kiosks? (Signifi: Smart Lockers, Spark, TED and key dispensers on SignifiVISION™.)
4. Who installs and supports the units in each country? (Signifi: designs, builds and installs its own systems, I10; works with 9,000+ field technicians in more than 45 countries, I6, I7.)

Also on the published comparison: authentication by badge or RFID, PIN, QR and biometrics; self-service (say "whenever employees can reach the unit", not "at any hour"). The published row "24/7 remote and on-site support" is unconfirmed: don't repeat it.

## F. "A day in the office" (illustrative scenario, not proof)
From the 2022 ITAM–TED brochure. A hypothetical day; always frame it as "Picture this", never as a customer.
1. **9:00 a.m., Hasan, first day.** His manager walks him to the tech café. Together they take his new laptop, phone and accessories from a Smart Locker with an automatically generated code.
2. **10:30 a.m., Samuel, laptop acting up.** Instead of booking a ticket or walking to a distant IT department, he goes to the nearby TED for face-to-face help. IT decides it needs a repair, and he drops the laptop off and picks up a loaner at the Smart Locker.
3. **3:00 p.m., Maria, IT support.** In SignifiVISION™ she sees four employees have dropped off devices for repair, and collects them all at once from the Smart Locker in the tech café.
4. **10:00 p.m., Li, working late.** She needs a camera flash for field work tomorrow. She "rents" one from a Smart Vending unit for a limited time and returns it.

Note: Samuel's laptop repair and loaner are illustrative; no customer result backs them yet. Pillar map: Hasan and Samuel → Higher service levels for your employees; Maria → Less work for IT; Li → Better asset accountability (time-limited loan). Don't reuse the brochure's "world's most sophisticated technology".

## G. INTERNAL: sales notes
Never in customer-facing material. No prices, package hours or timelines in the guide or in public pieces.

**API support packages (pre-sales deck, slides 23–25):**
| Package | Includes |
| --- | --- |
| All | REST APIs, webhooks, SSO via SAML 2.0, employee authorization via LDAP or an external API call |
| Standard | Sandbox and documentation; up to 10 hours; reply within 3 business days; remote; Mon–Fri 9–6 ET; 2 months; email |
| Premium | Adds architecture consultation and a dedicated contact; up to 20 hours; reply within 2 business days; 3 months; email and meetings |

Confirm the packages are current before quoting them.

**Implementation steps (slides 26–27):** MSA and support agreement → SOW and PO → kick-off → site surveys → planogram design with a sample of each product → brand assets → weekly touchpoints.

**Project timeline (T-45 to T-0):** sales order sign-off, kick-off, branding (10–15 days), test build, planogram, QA, training the day before and after install, vinyl, logistics, stabilization. Internal planning only; never quote it as a delivery promise.

**Partner notes:** LinkedIn's ITAM program was delivered with TD Synnex; Unisys is an ITAM partner. Names only in public (guide, Guidelines).

## H. Stale or unusable source claims
| Source | Says | Why not | Use instead |
| --- | --- | --- | --- |
| Pre-sales deck | "15 years" | Founded 2005 | 20+ years, since 2005 (I10) |
| Pre-sales deck | "9,000 technicians" | Updated | 9,000+ field technicians (I6) |
| signifi.com | 24/7 global remote and on-site support; "follow the sun" | Unconfirmed in the proof bank | More than 45 countries (I7) |
| signifi.com | "The only ITAM solution with full remote visibility" | Unprovable | Better asset accountability |
| 2022 brochure | "World's most sophisticated technology" | Unprovable | One platform for lockers, vending and TED |
| signifi.com | Canadian Tire testimonial on the ITAM page | A BOPIS customer, not ITAM proof | Santander (I1–I4) |
| signifi.com | "Integrated seamlessly" (logo strip) | Banned word; logos not cleared | "Connects to ServiceNow, BMC Remedy and other ITSM tools" |
| signifi.com | Stats band ("million employees served", etc.) | Numbers didn't render; unsourced | Nothing until sourced |

## I. Imagery
Best image per guide section, from `knowledge/sources/itam/web-images.md`. Use the `media.signifi.com` original, never the `_next/image` resize.

| Guide section | Image | Original URL | Caveat |
| --- | --- | --- | --- |
| One minute / cover | ITAM hero (#1) | https://media.signifi.com/app/uploads/2024/07/itam-hero.webp | — |
| The problem / before → after | Workplace with machines (#19) | https://media.signifi.com/app/uploads/2024/06/contact-us-bg.webp | Background use; alt text has a typo |
| How it works | Smart Locker with Companion vending (#5) | https://media.signifi.com/app/uploads/2024/07/Smart-LockerCompanion-ITAM.png | — |
| Pillar: Higher service levels for your employees | Tech Express Desk in a workplace (#3) | https://media.signifi.com/app/uploads/2024/06/TED.webp | — |
| Pillar: Less work for IT | Smart Locker stocked with IT peripherals (#20) | https://media.signifi.com/app/uploads/2024/06/Contact-us.webp | — |
| Pillar: Better asset accountability | SignifiVISION™ block (#12) | https://media.signifi.com/app/uploads/2024/04/Global-Reach.jpg | File name says "Global Reach"; check it shows the platform |
| Pillar: Enterprise grade | Security and safety (#13) | https://media.signifi.com/app/uploads/2024/07/security_safety.webp | — |
| Why Signifi / in-house build | Truly integrated (#14) | https://media.signifi.com/app/uploads/2024/07/Innovation_3.jpg | — |
| Product: Smart Locker | Companion XL locker (#2), XL Smart Locker (#7) | https://media.signifi.com/app/uploads/2024/08/CompanionXLlocker.webp · https://media.signifi.com/app/uploads/2024/07/xllockerlocker.webp | — |
| Product: TED | TED product card (#8) | https://media.signifi.com/app/uploads/2024/06/TED-Tech-Express-Desk.webp | — |
| Accessibility (ADA, Section 508) | Accessibility (#16) | https://media.signifi.com/app/uploads/2024/04/Security-Saftety-Certification.jpg | File name doesn't match; check the picture first |
| Integrations | ITSM partner logo strip (#4) | https://media.signifi.com/app/uploads/2024/07/LOGOS2.webp | Clear every logo before use; the page caption says "seamlessly" (banned) |
| Adjacent product | Security key dispenser (#9) | https://media.signifi.com/app/uploads/2024/08/key-sim-Dispenser-office-e1728311620178.jpg | Adjacent product; no "a key in seconds" claim |

**Don't use:** #18 Canadian Tire (BOPIS customer, not ITAM proof); #10 HD Smart Locker (cross-line); #15 global deployment (alt and file name don't match the section); #6 integration strip and the small `Untitled-design-300x26.png` (staging host `live-signifi-wp.pantheonsite.io`, will break: ask the web team for media.signifi.com copies); #17 custom solutions (check the picture first).

## J. Sources
- `knowledge/sources/itam/signifi-com-itam-page.md`: signifi.com ITAM page, read 16 Dec 2026 (public).
- `knowledge/sources/itam/signifi-overview-itam-deck.md`: "Signifi Overview – ITAM" pre-sales deck, Jun 2024 (internal).
- `knowledge/sources/itam/itam-ted-use-case-one-pager.md`: ITAM–TED use-case brochure, 2022 (public).
- `knowledge/sources/itam/web-images.md`: product images from the ITAM page.
- The ITAM project's `brief.md` (work folder): what the user settled on 16 Dec 2026.
- `knowledge/sources/itam/itam-financial-rewards-research.md`: ITAM industry ROI research summary (third-party, aggregated), supplied by Asad, 16 Dec 2026.

## K. Industry research (third-party; never Signifi proof)
Source: `knowledge/sources/itam/itam-financial-rewards-research.md`, an aggregated research summary of vendor blogs and analyst figures supplied by Asad, 16 Dec 2026. Every figure is a **third-party industry estimate**. Say "industry research" and name the source; never put one beside a Signifi number as if comparable.

**Usable in the guide (hardware lifecycle and custody: Signifi's lever)**
| # | Finding | Attributed to | How we use it |
| --- | --- | --- | --- |
| R1 | Hardware lifecycle extension is an estimated 40–60% of realised ITAM ROI, now larger than software licence recovery's 20–30% share; reuse and redeployment avoid overbuying and lower TCO | Evernex industry guide; industry stats roundup | Why now; cost of "devices don't come back" |
| R2 | ITAM is moving from a back-office function to board-level cost governance | Research summary | Why now |
| R3 | Automated workflows cut manual reconciliation hours; accurate asset data prevents duplicate buys and strengthens renewal negotiation | Industry blogs | Cost of the problem (labour, duplicate buys) |

**Not Signifi's lever: software asset management (SAM) context only. Never in the guide or any customer piece as a Signifi outcome.**
| Finding | Attributed to |
| --- | --- |
| 20–30% lower software spend; ~17% licence recovery at renewal; 67% lower true-up cost; 80% less audit effort | Industry blogs; ServiceNow ebook |
| Typical first-year ROI 200–600%; payback 3–9 months | USU ROI calculator |
| $3–$7 return per dollar in year one; $4–$12 over three years | Industry blog |
| ~30% first-year cost savings, then at least 5% a year for five years | Gartner, via Lansweeper |
| Up to 15x software cost-out ROI | Deloitte |
| Noncompliance cut by up to 70% | Industry stats |
| A retailer: $30M+ saved, 300% ROI over four years | Stats roundup |
| Worked example: a 500-employee organization with $5M IT spend gets $750K–$1.5M first-year value from a $180K–$320K implementation; ServiceNow models ~$5.8M a year from SAM alone at 10,000 employees | Research summary; ServiceNow |

Caution: the summary aggregates secondary sources; check the original before any figure appears in a published piece, and Harry approves any number used.
