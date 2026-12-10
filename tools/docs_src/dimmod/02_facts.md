# 3 · The four steps and fact tables

## The four-step dimensional design process (Kimball)

| Step | Question to ask | Retail example (lecture 12) |
|---|---|---|
| 1. Select the business process | What does the organization **do** that we measure? (an activity, not a department) | Customer purchases (POS sales) |
| 2. Declare the grain | "How do you describe **one row** of the fact table?" Choose the lowest (atomic) grain | One product on one sales transaction |
| 3. Identify the dimensions | Who, what, where, when, why, how? (must be single-valued at the grain) | Date, product, store, promotion, cashier, payment method |
| 4. Identify the facts | What is the process **measuring**? Numbers true at the grain, ideally additive | Sales quantity, unit prices, extended sales/discount/cost amounts, gross profit |

- One process can feed another (orders → shipments → invoices): a series of fact tables.
- Store derived facts that business users need often (gross profit = extended sales − extended cost) to avoid calculation errors.
- *Extended* = unit value × quantity (the total for the row). Unit prices are nonadditive, extended amounts additive.

## Fact table keys

- Columns: **foreign keys** (to dimensions) + **measures** (+ degenerate dimensions).
- FKs should not be NULL (use unknown rows, see chapter 4). Many-to-one from fact to each dimension.
- PK options:
  - **Compound key**: a set of FKs (+ a degenerate dimension if the FKs alone are not unique, e.g. the same product twice on a day in one store → add `receipt_number`).
  - **Surrogate key** (`serial`) for the fact row.
- Store the **lowest possible grain**; avoid pre-summarized data.

## Additivity

| Type | Sum across | Example |
|---|---|---|
| Additive | All dimensions | Quantity sold, sales amount, new members, quantity sold per day |
| Semiadditive | Some dimensions, **not time** | Quantity on hand, account balance, active members at month end |
| Nonadditive | None | Unit price, averages, percentages, temperature |

Test: group by all dimensions except one and sum. Does the sum still mean something? Levels (stock, balance) → semiadditive; deltas/flows (sold, received) → additive. For nonadditive facts store the parts (e.g. total visits and members, not the average).

## Fact table types

| Type | One row = | Updated? | Example |
|---|---|---|---|
| Transaction | One event | Never (insert only) | One product on a receipt; one bank transaction |
| Periodic snapshot | The state at the end of a period (day/week/month) | Never; new rows each period | Stock per product per store per day; balance per month |
| Accumulating snapshot | One item through a known process with fixed steps | **Yes**, each time a step happens | An order: ordered → paid → shipped → delivered; claim reported → approved → paid |
| Factless (event) | An event or coverage with no number | Insert | Student attendance; products on promotion per store per day (count column = 1) |
| Consolidated | Several processes combined at the same grain | Rebuilt | Forecast vs actual sales per product per month |

**Accumulating snapshot details**: one date key per step; a step that hasn't happened yet gets date key **`-1`** (a "not happened yet" row in `dim_date`). Lag facts (days between steps, e.g. receipt → inspection) stay **NULL** until the step happens (SUM/AVG skip NULLs; a placeholder like -99 would be counted).

**Factless**: "which products on promotion did not sell?" = products in the promotion coverage table **EXCEPT** products in the sales fact (set difference).

**Complementary fact tables**: keep a transaction table (detail) *and* a periodic snapshot (easy totals); accept the redundancy, but share the dimensions.

## Inventory: three models (lecture 12)

| Model | Grain | Typical facts |
|---|---|---|
| Periodic snapshot | Product × store × day | Quantity on hand (semi), quantity sold (additive), value at cost / at latest selling price (semi) |
| Transactions | One inventory transaction | Transaction amount (+ transaction type dimension: receive, ship, return…) |
| Accumulating snapshot | One product lot | Date received/inspected/bin placed/shipped keys, quantities, lags |

## Avoid

- **Centipede fact tables**: a separate dimension for every level (date, week, month, year, brand, category…). Put the hierarchy levels inside one dimension instead.
- Mixing grains in one fact table: a different grain = a new fact table.
