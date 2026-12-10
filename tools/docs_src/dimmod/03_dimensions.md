# 4 · Dimensions and schemas

## Good dimension attributes

Descriptive (words, not codes), complete (no missing values), consistent (one spelling/format), valid. Dimensions hold the hierarchies, so users can filter, group and drill up/down.

## Dimension keys

| Key | Use |
|---|---|
| Surrogate PK (single column) | Best practice for every dimension (`serial`). Exception: date dimension, PK = meaningful integer `YYYYMMDD` |
| Natural key (NK) | The source system key (product number, store number): keep it as an attribute / alternate key |
| SOR column | Which source system (System Of Record) the NK comes from; NK + SOR together are unique if two systems reuse numbers |
| Smart key | An NK with meaning in its parts (`HW2_HHD8W_…`): split the meaning into attributes, keep a surrogate PK (smart keys get inconsistent over time) |
| Durable (supernatural) key | Stays the same for the real-world thing even when the NK or the SCD2 row changes |

## Unknown, missing, invalid, not-yet

Fact FKs should not be NULL (joins drop NULLs and results mislead). Add special rows to the dimension, coded the same way in all dimensions, e.g.:

| key | meaning |
|---|---|
| `-1` | Not happened yet / unknown (e.g. `paid_date_key` in an accumulating snapshot) |
| `-888` | Missing in the source |
| `-999` | Invalid in the source |

Also a "No promotion" row in the promotion dimension.

## Date and time

- **Date dimension**: one row per day, made in advance. PK `20261201`; attributes: full date (AK, used by ETL), weekday, month, quarter, year, fiscal periods, holiday and weekday indicators. Used as a conformed dimension.
- **Time of day**: either a timestamp column in the fact table, or a **time dimension** (one row per minute, e.g. `time_key 1745`, hour 17, period "After work"). Time and date are separate dimensions.
- **Role-playing dimension**: one physical dimension used in several roles (order date, ship date, delivery date). Handle with one **view per role**, or join the dimension several times with **aliases**:

```
select o.full_date as order_date, s.full_date as ship_date, f.amount
from fact_orders f
join dim_date o on f.order_date_key = o.date_key
join dim_date s on f.ship_date_key  = s.date_key;
```

## Hierarchies

| Kind | Meaning | Handling |
|---|---|---|
| Balanced (fixed) | Same number of levels everywhere: country → region → city | Columns for each level in one dimension |
| Ragged | Some levels skipped in some branches | Fill the gap with "Not applicable" or the value of the level above |
| Unbalanced | Branches have different depths (org charts) | Recursive pointer or bridge table |

- **Recursive pointer**: `manager_key` FK to `employee_key` in the same table. Simple, but hard to navigate top-down with SQL/BI tools.
- **Hierarchy bridge table** (best practice): one row per (parent, child) pair at every distance, incl. each employee with itself (levels = 0), with `number_of_levels`, top/bottom indicators. Join fact → bridge on child, bridge → dimension on parent, to sum all sales under a manager.

## Other dimension techniques

| Technique | When |
|---|---|
| Outrigger | A dimension points to another dimension (geography, hire date, organization of an employee): different source or update rhythm |
| Junk dimension | Many low-cardinality flags/codes (order status, payment type, promo status) combined in one dimension instead of many tiny ones |
| Causal dimension | Why it happened, e.g. promotion (price cut, display, ad, coupon) |
| Multivalued dimension | Many-to-many (patient ↔ diagnoses): pick one value (loses info), fixed columns (repeating groups) or a **bridge table** with a group key (best) |
| Value band | Ranges instead of exact values (age band, income band) |
| Hot-swappable / custom groups | Different business functions want different versions/groupings of a dimension |
| Mini-dimension | Rapidly changing attributes split off (SCD type 4, chapter 5) |

## Schemas

| Schema | Shape | Notes |
|---|---|---|
| Star | Fact in the middle, one denormalized table per dimension | Easy to query and understand, good performance: the default |
| Snowflake | Dimension hierarchy normalized: product → subcategory → category; the fact points to the lowest level | Discouraged: harder for users, more joins, slower, saves little space |
| Multidimensional (cube) | Cells = measures, axes = dimensions | Proprietary storage (OLAP), drill up/down |
| Multifact (constellation) | Several fact tables sharing **conformed** dimensions | Compare processes *through* the shared dimensions, never by joining fact tables directly |

## Bus architecture

- **Conformed (shared) dimensions** (date, product, store…) used by all fact tables make the data consistent and let you plug in new fact tables.
- **Bus matrix**: rows = business processes, columns = dimensions, X where a process uses a dimension. Each row usually becomes one fact table.
