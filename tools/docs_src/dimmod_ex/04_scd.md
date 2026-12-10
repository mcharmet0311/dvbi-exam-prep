# 4 · Slowly changing dimensions

## Exercise 11 · Apply the SCD types (core, 25 min)

`dim_customer` has this row:

| customer_key | name | city | segment |
|---|---|---|---|
| 7 | Ida Hansen | Aalborg | Silver |

On 1 June 2026 Ida moves to Aarhus.

1. Draw `dim_customer` after the move when `city` is handled as
   - a) SCD type 0
   - b) SCD type 1
   - c) SCD type 2 (add the columns you need; Ida has been a customer since 2024-01-01)
   - d) SCD type 3
2. Which type would you choose for each attribute, and why?
   - a) A typo in a customer's name is corrected.
   - b) The city, when management wants sales per city "as was".
   - c) The date of birth.
   - d) The sales region during a reorganization, when old and new regions must be compared side by side for a year.
   - e) The loyalty level, which changes every month for many customers.
3. In type 2, which value is not unique any more: the surrogate key or the durable key? Which of them does the fact table's foreign key point to?

## Exercise 12 · "As is" vs "as was" (core, 25 min)

`dim_customer` (SCD type 2):

| customer_key | customer_durable_key | name | city | effective_date | ineffective_date | current_indicator |
|---|---|---|---|---|---|---|
| 1 | 1 | Ida Hansen | Aalborg | 2024-01-01 | 2026-06-01 | false |
| 2 | 2 | Oliver Lund | Odense | 2025-03-01 | 9999-12-31 | true |
| 3 | 1 | Ida Hansen | Aarhus | 2026-06-01 | 9999-12-31 | true |

`fact_sales`:

| customer_key | date_key | amount |
|---|---|---|
| 1 | 20260115 | 200 |
| 2 | 20260302 | 150 |
| 1 | 20260420 | 100 |
| 3 | 20260705 | 300 |
| 2 | 20260901 | 50 |

1. Revenue per city **as was**. Write the SQL, then compute the result by hand.
2. Revenue per city **as is**. Write the SQL, then compute the result by hand.
3. Suppose the move had been recorded as **SCD type 1** (Ida's one row overwritten with Aarhus). What does the query from question 1 return now? Explain the difference in two sentences.
4. Ida buys for 80 on 2026-12-01. Which `customer_key` does the new fact row get, and how does the ETL find it?
5. A sale of Ida's from 2026-05-30 arrives late, today. Which key, and how do you find it in SQL?

## Exercise 13 · Mini-dimensions and type 7 (extra, 15 min)

1. A customer profile mini-dimension (SCD type 4) has the bands loyalty level (Bronze, Silver, Gold) and credit band (Low, Medium, High). How many rows does it have with 1,000 customers? With 1 million?
2. Ida is Silver/High in March and Gold/High in October. Where is this history kept: in `dim_customer`, in the mini-dimension, or in the fact table?
3. Type 5: which column is added to `dim_customer`, and what happens to it in October?
4. Type 7: the fact table holds `customer_key` and `customer_durable_key`. Which key do you join to which table for "as is", and which for "as was"?
5. What is lost with band values, compared to exact values?
