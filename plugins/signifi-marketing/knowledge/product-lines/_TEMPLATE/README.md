# <Product line name>

To add a product line, run `/signifi-marketing:update-knowledge new product line <name>`. It copies this folder to `knowledge/product-lines/<slug>/` (lowercase, hyphens) and then:

1. No guide yet? Run `/signifi-marketing:write-messaging-guide <line> new` to draft one in the short format (`templates/messaging-guide.md`). Review it with `/signifi-marketing:review-messaging-guide`. Once the user approves it, `update-knowledge` saves it here as `messaging-guide.md`.
2. Add a row to `knowledge/registry/sources.csv` (kind `messaging-guide`, product_line `<slug>`).
3. Optional extras:
   - `sales-process.md` (from `templates/sales-process.md`), if this line sells differently from `knowledge/sales-process/`.
   - `reference-work/<name>/`, for a finished piece worth copying.
   - `proof-bank.md`, if numbers live outside the guide. Company-wide claims stay in `knowledge/company/proof-bank.md`.
4. Fill in the table below.

| Field | Value |
| --- | --- |
| Product line | |
| Owner | |
| Messaging guide | `messaging-guide.md` |
| Segments it sells into | |
| Approved proof lives in | `knowledge/company/proof-bank.md`, plus `messaging-guide.md` → Proof bank |
