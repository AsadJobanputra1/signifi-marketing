# <Product line name>

A product line starts with its messaging guide (see `WORKFLOW.md`, Rules):

1. Run `/signifi-marketing:messaging-guide <line> new` to draft the guide in the short format (`templates/messaging-guide.md`). It is reviewed in the same run.
2. When the user approves it, run `/signifi-marketing:update-knowledge new product line <name>`. It copies this folder to `knowledge/product-lines/<slug>/` (lowercase, hyphens), saves the guide there as `messaging-guide.md`, and then:
3. Add a row to `knowledge/registry/sources.csv` (kind `messaging-guide`, product_line `<slug>`).
4. Optional extras:
   - `sales-process.md` (from `templates/sales-process.md`), if this line sells differently from `knowledge/sales-process/`.
   - `reference-work/<name>/`, for a finished piece worth copying.
   - `proof-bank.md`, if numbers live outside the guide. Company-wide claims stay in `knowledge/company/proof-bank.md`.
5. Fill in the table below.

| Field | Value |
| --- | --- |
| Product line | |
| Owner | |
| Messaging guide | `messaging-guide.md` |
| Segments it sells into | |
| Approved proof lives in | `knowledge/company/proof-bank.md`, plus `messaging-guide.md` → Proof bank |
