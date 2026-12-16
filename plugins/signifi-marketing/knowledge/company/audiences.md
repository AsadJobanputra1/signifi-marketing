# Audiences

Full assumptions: `knowledge/sales-process/sales-process-icp.md`.

## Segments, in priority order

| # | Segment | What they share | Proof |
|---|---|---|---|
| A | Big-box retail (home improvement, general merchandise, grocery, pharmacy) | 500+ stores, 20–100+ shared devices per store | Lowe's |
| B | Warehouses, DCs, 3PLs, publishers | Many costly scanners per site; time and charging pain | Penguin Random House, Amazon |
| C | Airlines and aviation maintenance | Tools and parts that must be traceable | Southwest Airlines |
| D | Fleet, delivery, parcel | Vehicle keys, fuel cards, handhelds | None live |
| E | Manufacturing | Scanners, tablets, tools across shifts | Micron (vending and lockers) |
| F | Healthcare and government | Government needs FedRAMP | None yet |

## The buying committee (a document must survive the meetings we are not in)

| Role | Part in the deal | Cares about | Fears | Persona file |
|---|---|---|---|---|
| VP / SVP Store Operations | Economic buyer, sponsor | Manager time, devices ready, store execution | Sponsoring a program that stalls | `knowledge/personas/vp-store-ops.md` |
| Store technology / IT | Champion or blocker | Fleet, refresh budget, tickets | Another system to support | `knowledge/personas/it-security.md` |
| Information security | Can veto | Data, access, network | Unvetted hardware | `knowledge/personas/it-security.md` |
| Asset protection / loss prevention | Ally | Shrink, chain of custody | Losses they can't trace | `knowledge/personas/asset-protection.md` |
| Finance / FP&A | Approves the case | Payback, capex vs opex | Savings that never show up | `knowledge/personas/finance.md` |
| Procurement | Runs the contract | Price, terms, vendor risk | Lock-in | `knowledge/personas/procurement.md` |
| Warehouse site GM / VP Operations | Decides with IT | Scanners ready, throughput | Downtime at shift start | `knowledge/personas/warehouse-gm.md` |
| VP / Product lead, Online Delivery (grocery) | Primary buyer; builds the case for finance | Delivery promise kept at peak, online order growth, partner service levels | Late, wrong and cancelled orders | `knowledge/personas/vp-online-delivery.md` |
| Airline technical operations | Decides with quality and compliance | Traceability, aircraft ready | An audit finding | `knowledge/personas/airline-tech-ops.md` |
| CIO / VP IT (IT Asset Management) | Primary buyer and sponsor; delegates evaluation to end-user computing and the service desk | Employees productive fast, IT hours back, every device accounted for, ServiceNow as the record | Another island of hardware to babysit | `knowledge/personas/cio-vp-it.md` (full ITAM committee: `product-lines/itam/messaging-guide.md`, Communication Pillars by Role) |

Story at three heights: one store's bad morning → multiplied across the chain → a line on the P&L.
