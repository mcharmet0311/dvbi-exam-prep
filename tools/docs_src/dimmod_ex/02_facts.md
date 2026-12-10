# 2 · Facts and the four steps

## Exercise 4 · Four-step design: PedalPal bike rentals (core, 30 min)

*PedalPal* rents city bikes through an app. A customer picks up a bike at one station and returns it at another. The app records for each rental: a rental id, the customer (with subscription type: pay-as-you-go, monthly, yearly), the bike (bike number, type: city/electric/cargo), the start station and end station (name, district, city), the start time and end time, the minutes ridden, the distance in km, the price charged and, if used, a discount code (e.g. STUDENT10).

Management wants to know: the number of rentals and the revenue per station, district, day, weekday and **time of day** (morning, lunch, afternoon, evening); the minutes ridden per bike type; and how much the discount codes cost.

1. Write the four steps of the dimensional design process for PedalPal's rentals.
2. Draw the star schema: tables, PK, FK, the main attributes.
3. Two columns of the fact table point to the same dimension. What is this called, and how do you query it?
4. Many rentals have no discount code. What do you store in the fact table for them?
5. Where does the rental id go?
6. Which of your facts are additive, semiadditive or nonadditive? Should you store *average speed*?

## Exercise 5 · Additive or not? (core, 15 min)

Classify each fact as additive, semiadditive or nonadditive. For the semiadditive ones: across which dimension can't you sum?

A bank, `fact_account_month` (one row per account per month):

| Fact | Meaning |
|---|---|
| `deposits_amount` | Money deposited during the month |
| `transactions_count` | Number of transactions during the month |
| `balance_end_of_month` | Balance on the last day of the month |
| `interest_rate` | Interest rate of the account that month (%) |
| `avg_daily_balance` | Average balance over the days of the month |

A parking garage, `fact_garage_hour` (one row per garage per hour):

| Fact | Meaning |
|---|---|
| `cars_entered` | Cars that drove in during the hour |
| `cars_parked` | Cars in the garage at the end of the hour |
| `occupancy_pct` | `cars_parked` as % of the spaces |

Then: how would you store the data so the bank's average daily balance **can** be computed correctly for a quarter or for all accounts?

## Exercise 6 · Which fact table? (core, 20 min)

1. Which fact table type (transaction, periodic snapshot, accumulating snapshot, factless, consolidated) fits each need?
   - a) Every scan at the checkout of a supermarket.
   - b) The number of free bikes at each PedalPal station every hour.
   - c) A mortgage: application submitted → credit check → approved → paid out.
   - d) Which students attended which lecture.
   - e) Budget vs actual costs per department per month in one table.
   - f) Each bank account's balance at the end of every month.
   - g) The products that were on a promotion display in a store on a day.
2. With the table for (g) and a sales fact table, how do you find the products on display that did **not** sell? Which SQL operator?
3. Mortgage ML-88 (amount 2,400,000) was submitted on 3 Nov 2026 and credit-checked on 10 Nov 2026. Today is 16 Nov 2026. Fill in its row:

| application_no | submitted_date_key | credit_check_date_key | approved_date_key | paid_out_date_key | loan_amount | days_submit_to_check | days_check_to_approval |
|---|---|---|---|---|---|---|---|
| ML-88 | | | | | | | |

4. It is approved on 20 Nov 2026. What changes in the row? Is a new row inserted?
