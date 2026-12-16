# Knowledge

What the marketing team knows about Signifi. These files are the source of truth; nothing is synced from anywhere else. Change them only with `/signifi-marketing:update-knowledge`, in the marketplace repo. Every file is listed in `registry/sources.csv`.

| Path | What | Read it when |
|---|---|---|
| `company/proof-bank.md` | The only numbers and claims any document may use, each with its caveat and status, plus the open conflicts | Before writing or checking any claim |
| `company/messaging.md` | Short version: headline, tagline, category, the five pillars | Every piece |
| `company/audiences.md` | Segments A–F and the buying committee, mapped to personas | Writing a brief |
| `company/customers-and-competition.md` | Internal customer name → public label; Arc summary | Naming anyone |
| `company/product.md` | Product, users, brand commitments, accessibility rules (older; the proof bank wins) | Design and positioning |
| `company/writing-principles.md` | Feature → which means → benefit → impact; specifics; one ask; the value equation | Writing anything |
| `company/lessons-learned.md` | Standing preferences from building the Airline deck | Decks and ROI |
| `product-lines/<line>/` | Messaging guide per product line (`hd-locker/`, `refrigerated-bopis-locker/`, `itam/`), reference work, `_TEMPLATE/`. A new line starts with its guide (`/signifi-marketing:messaging-guide`); `update-knowledge` then creates the folder | Every piece for that line |
| `sales-process/sales-process-icp.md` | Stages, committee, ICP, qualification, offer ladder (all assumptions until confirmed) | Sales material, reviews |
| `personas/` | One buyer per file, for `buyer-reviewer` | Reviews |
| `sources/` | Raw inputs: Arc research, battlecard, retention analysis, brochure copy, PDFs | Research; never quote a number from here unless it is in the proof bank |
| `registry/sources.csv` | Index of every knowledge file with its version | Recording what a deliverable was built from |

The design system is in `../brand/`, and images are in `../assets/images/`.
