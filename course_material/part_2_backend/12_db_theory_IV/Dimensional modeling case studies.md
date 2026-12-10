# Dimensional modeling case studies

_Source: Dimensional modeling case studies.html — 33 slides_

## 1. Dimensional modeling case studies

## 2. Overview

1. Retail sales
2. Inventory
3. Procurement

Case studies from chapters 3, 4 and 5 of *The Data Warehouse Toolkit* by Ralph Kimball and Margy Ross

## 3. Four-step dimensional design process

1. Select the business process
  - What does the organization do (e.g., receive payments, handle service calls)
  - Output from one business process can be the input to another process (series of fact tables)
  - Not defined by organizational business units, but by the activity being measured (e.g., *orders* is one process, used by sales, marketing, and finance)
2. Declare the grain
  - “How do you describe a single row in the fact table?”
    - E.g., one row for each product scanned at the cash register on a customer’s sales transaction
3. Identify the dimensions
  - “How do business people describe the data resulting from measuring the business process?”
  - The who, what, where, when, why, and how of the business process
4. Identify the facts
  - “What is the process measuring?”
    - Here we determine precisely what goes into the columns of the fact table: which numbers are stored in each row
  - Typically, numeric additive measures (e.g., dollars and quantity)

## 4. Retail case study

- 100 stores
- Approximately 60,000 individual products in each store
- Stock keeping unit (SKU) is an individual product
- Point-of-sale (POS) systems scan the products at the cash registers
- Data on vendor deliveries

## 5. Four-step dimensional design process - retail sales

1. Select the business process
  - Customer purchases
2. Declare the grain
  - One product on one sales transaction
3. Identify the dimensions
  - Date, product, store, promotion, cashier, and payment method
4. Identify the facts
  - Sales quantity, regular unit price, discount unit price, net unit price, and unit cost
  - Extended discount (quantity * discount), extended sales dollar amount (quantity * net unit price), extended cost dollar amount (quantity * unit cost)
    - Extended = multiplied by the sales quantity (the total for the row), e.g., discount $1 per can, extended discount $2 for two cans
  - Gross profit = extended sales dollar amount – extended cost dollar amount
    - Storing this important derived fact in the fact table minimizes errors in business user calculations

## 6. Fact table

![The Retail Sales Fact table with the columns Date Key, Product Key, Store Key, Promotion Key, Cashier Key and Payment Method Key (all FK), POS Transaction # (DD), Sales Quantity, Regular Unit Price, Discount Unit Price, Net Unit Price, Extended Discount Dollar Amount, Extended Sales Dollar Amount, Extended Cost Dollar Amount and Extended Gross Profit Dollar Amount. The Date, Store and Cashier Dimensions on the left and the Product, Promotion and Payment Method Dimensions on the right are linked to their foreign keys](Dimensional modeling case studies_img/s06_1.svg)

Primary key of the Retail Sales Fact table:

- Product Key and
- POS Transaction #

Degenerate dimension (no associated dimension), can be used to group all products purchased in a single transaction

Non-additive (we might sell several products at the given value)

## 7. Fact table - example

- A customer buys 2 cans of chicken soup: the regular price is $5 per can, with a discount of $1 per can
- In the Retail Sales Fact table this is one row (one product on one POS transaction) with these facts:

| Fact | Value | Calculation |
|---|---|---|
| Sales Quantity | 2 |  |
| Regular Unit Price | $5.00 |  |
| Discount Unit Price | $1.00 |  |
| Net Unit Price | $4.00 | $5.00 – $1.00 |
| Unit Cost | $2.50 | what one can costs the store |
| Extended Discount Dollar Amount | $2.00 | 2 * $1.00 |
| Extended Sales Dollar Amount | $8.00 | 2 * $4.00 |
| Extended Cost Dollar Amount | $5.00 | 2 * $2.50 |
| Extended Gross Profit Dollar Amount | $3.00 | $8.00 – $5.00 |

Summing over many rows (e.g. all sales of a day) makes sense for the quantity and the extended amounts, not for the unit amounts (non-additive)

## 8. Date dimension – made in advance

![The attributes of the Date Dimension: Date Key (PK), Date, Full Date Description, Day of Week, Day Number in Calendar Month, Day Number in Calendar Year, Day Number in Fiscal Month, Day Number in Fiscal Year, Last Day in Month Indicator, Calendar Week Ending Date, Calendar Week Number in Year, Calendar Month Name, Calendar Month Number in Year, Calendar Year-Month (YYYY-MM), Calendar Quarter, Calendar Year-Quarter, Calendar Year, Fiscal Week, Fiscal Week Number in Year, Fiscal Month, Fiscal Month Number in Year, Fiscal Year-Month, Fiscal Quarter, Fiscal Year-Quarter, Fiscal Half Year, Fiscal Year, Holiday Indicator, Weekday Indicator, SQL Date Stamp and more](Dimensional modeling case studies_img/s08_2.svg)

| Date Key | Date | Full Date Description | Day of Week | Calendar Month | Calendar Quarter | Calendar Year | Fiscal Year-Month | Holiday Indicator | Weekday Indicator |
|---|---|---|---|---|---|---|---|---|---|
| 20130101 | 2013-01-01 | January 1, 2013 | Tuesday | January | Q1 | 2013 | F2013-01 | Holiday | Weekday |
| 20130102 | 2013-01-02 | January 2, 2013 | Wednesday | January | Q1 | 2013 | F2013-01 | Non-Holiday | Weekday |
| 20130103 | 2013-01-03 | January 3, 2013 | Thursday | January | Q1 | 2013 | F2013-01 | Non-Holiday | Weekday |
| 20130104 | 2013-01-04 | January 4, 2013 | Friday | January | Q1 | 2013 | F2013-01 | Non-Holiday | Weekday |
| 20130105 | 2013-01-05 | January 5, 2013 | Saturday | January | Q1 | 2013 | F2013-01 | Non-Holiday | Weekend |
| 20130106 | 2013-01-06 | January 6, 2013 | Sunday | January | Q1 | 2013 | F2013-01 | Non-Holiday | Weekend |
| 20130107 | 2013-01-07 | January 7, 2013 | Monday | January | Q1 | 2013 | F2013-01 | Non-Holiday | Weekday |
| 20130108 | 2013-01-08 | January 8, 2013 | Tuesday | January | Q1 | 2013 | F2013-01 | Non-Holiday | Weekday |

## 9. Product dimension

![The attributes of the Product Dimension: Product Key (PK), SKU Number (NK), Product Description, Brand Description, Subcategory Description, Category Description, Department Number, Department Description, Package Type Description, Package Size, Fat Content, Diet Type, Weight, Weight Unit of Measure, Storage Type, Shelf Life Type, Shelf Width, Shelf Height, Shelf Depth and more](Dimensional modeling case studies_img/s09_3.svg)

Is a natural key.
It is also a smart key (Database Theory II): parts of it have a meaning.
It consists of values like e.g. 2341 1452This part of the code might indicate the manufacturer. The manufacturer information can be incorporated as a separate attribute in the dimension table while keeping the natural key. 2995 3244

## 10. Store dimension

![The attributes of the Store Dimension: Store Key (PK), Store Number (NK), Store Name, Store Street Address, Store City, Store County, Store City-State, Store State, Store Zip Code, Store Manager, Store District, Store Region, Floor Plan Type, Photo Processing Type, Financial Service Type, Selling Square Footage, Total Square Footage, First Open Date, Last Remodel Date and more](Dimensional modeling case studies_img/s10_4.svg)

As there can be many cities with the same name, but located in different states, we need this attribute

Example rows (a few of the attributes):

| Store Key | Store Number (NK) | Store City | Store State | Store City-State | … |
|---|---|---|---|---|---|
| 1 | 101 | Springfield | Illinois | Springfield, Illinois | … |
| 2 | 102 | Springfield | Massachusetts | Springfield, Massachusetts | … |
| 3 | 103 | Portland | Oregon | Portland, Oregon | … |
| 4 | 104 | Portland | Maine | Portland, Maine | … |

Grouping by Store City and Store State works, but BI tools and filters use one column per level: by Store City alone, the two Springfields become one. Store City-State is unambiguous on its own

The dimension would be able to hold multiple hierarchies, like

- a geographical hierarchy and
- a hierarchy of store districts and regions.

## 11. Promotion dimension

![The attributes of the Promotion Dimension: Promotion Key (PK), Promotion Code, Promotion Name, Price Reduction Type, Promotion Media Type, Ad Type, Display Type, Coupon Type, Ad Media Name, Display Provider, Promotion Cost, Promotion Begin Date, Promotion End Date and more](Dimensional modeling case studies_img/s11_5.svg)

The promotionPromotion What the store does to increase the sales of a product for a period, i.e. the conditions under which the product is sold: a temporary price reduction, an end-aisle display, a newspaper ad, or a coupon (often several of these together) E.g., chicken soup at $1 off per can for one week, advertised in the weekly newspaper ad and placed on an end-aisle display: one row in the Promotion Dimension dimension is a causal dimension.

*Causal dimension:* Describes factors thought to cause a change in product sales

*This promotion dimension will hold a new row for each promotion*

*Include a “no promotion” row to avoid NULL values in the fact table Promotion Key (NULLS will often be disregarded in subsequent user queries)*

## 12. Which products on promotion did not sell? Factless fact table

- Grain in the “Promotion Coverage Facts” table: One row for each product on promotion in each store each day
  - As this is a different grain than the “Retail Sales Fact” table we need a new fact table
- Promotion Count always = 1: To help a BI tool avoid counting on one of the foreign keys
- Which products on promotion did not sell:
  1. Get the products on promotion for a given period (using the Promotion Coverage Facts table)
  2. Get the products sold from the “Retail Sales Fact” and determine the *set difference*
    - *Set difference* in this context: All the products on promotion except the products sold

![The factless fact table Promotion Coverage Facts with Date Key, Product Key, Store Key and Promotion Key (all FK) and Promotion Count (=1). Its keys link to the Date Dimension (Date Key, Date, Day of Week, Calendar Month, Calendar Quarter, Calendar Year), the Store Dimension (Store Key, Store Number, Store Name, Store District, Store Region), the Product Dimension (Product Key, SKU Number, Product Description, Brand Description, Category Description) and the Promotion Dimension (Promotion Key, Promotion Code, Promotion Name, Promotion Media Type, Promotion Begin Date). The Retail Sales Fact table (Date Key, Product Key, Store Key, Promotion Key, Sales Quantity and more) links to the same Product Dimension](Dimensional modeling case studies_img/s12_6.svg)

![A Venn diagram: the products on promotion (from Promotion Coverage Facts) are Tea, Jam, Coffee and Pasta; the products sold (from Retail Sales Fact) are Coffee, Pasta, Milk and Bread. The part of the promotion circle outside the sold circle is shaded: On promotion EXCEPT sold = Tea, Jam. Under it: We sold coffee and pasta (on promotion) and milk and bread (not on promotion). The set difference finds tea and jam: on promotion, but not sold.](Dimensional modeling case studies_img/s12_7.svg)

> **Speaker notes:** Example query with set difference for the dvdrental database: SELECT actor_id FROM actor EXCEPT ( SELECT actor_id FROM film_actor fa where actor_id > 2 )

## 13. Snowflaking

- Seek to avoid normalizing dimensions (snowflaking)
  - Harder to understand for business users
  - More complex queries
  - Can result in slower query performance
  - Snowflaking often only reduces disk usage marginally

![A snowflaked product dimension: the Product Dimension has the foreign keys Brand Key, Package Type Key and Storage Type Key to the Brand, Package Type and Storage Type Dimensions. The Brand Dimension has a Category Key to the Category Dimension, which has a Department Key to the Department Dimension, and the Storage Type Dimension has a Shelf Life Type Key to the Shelf Life Type Dimension](Dimensional modeling case studies_img/s13_8.svg)

**Without snowflaking:** each foreign key (tinted, left) is replaced by the attributes of the tables it leads to

![The same Product Dimension without snowflaking: Product Key (PK), SKU Number (Natural Key), Product Description, Brand Description, Category Description, Department Number, Department Description, Package Type Description, Fat Content, Weight, Weight Unit of Measure, Storage Type Description, Shelf Life Type Description, Shelf Width, Shelf Height, Shelf Depth and more. Brand Description to Department Description come from the Brand, Category and Department Dimensions, Package Type Description from the Package Type Dimension, and Storage Type Description and Shelf Life Type Description from the Storage Type and Shelf Life Type Dimensions](Dimensional modeling case studies_img/s13_9.svg)

Brand, Category and Department Dimensions

Package Type Dimension

Storage Type and Shelf Life Type Dimensions

## 14. Avoid “centipede” fact tables

- Avoid too many dimensions
- Seek to have similar attributes in the same dimensions

![A centipede fact table: the POS Retail Sales Transaction Fact table has 21 foreign keys, to the Date, Week, Month, Quarter, Year, Fiscal Year and Fiscal Month Dimensions, the Product, Brand, Category, Department and Package Type Dimensions, the Store, Store County, Store State, Store District, Store Region and Store Floor Plan Dimensions, and the Promotion, Promotion Reduction Type and Promotion Media Type Dimensions. Then follow POS Transaction Number (DD), Sales Quantity and the extended discount, sales, cost and gross profit dollar amounts](Dimensional modeling case studies_img/s14_10.svg)

## 15. Inventory

## 16. Value chain

![The value chain of the retailer as six steps in a row, each leading to the next. Warehouse level: Issue Purchase Order to Manufacturer, Receive Warehouse Deliveries and Warehouse Product Inventory. Store level: Receive Store Deliveries, Store Product Inventory and Retail Sales. An arrow goes to each step from the note: Operational source systems produce transactions or snapshots at each step](Dimensional modeling case studies_img/s16_11.svg)

Operational source systems produce transactions or snapshots at each step

## 17. Inventory model I: periodic snapshots

- Granularity is e.g., day, week, or month
- Take a snapshot of the inventory at certain periods (e.g., daily, weekly, or monthly)

![The Store Inventory Snapshot Fact table with Date Key, Product Key and Store Key (all FK), Quantity on Hand, Quantity Sold, Inventory Dollar Value at Cost and Inventory Dollar Value at Latest Selling Price. Its keys link to the Date, Store and Product Dimensions](Dimensional modeling case studies_img/s17_12.svg)

- How many units of a product in warehouse and/or store for e.g., a given day
- Semiadditive fact: Can be summed over stores, but not over dates as we are measuring levels

- How many units of a product leaving store (or warehouse)
- Fully additive as it gives daily deltas (changes)

Cost: How much it costs the retail store to buy the products.
Latest selling price: Approximately how much it is currently worth in the market

If we are measuring in levels → semiadditive
If we are measuring in deltas (changes) → fully additive

## 18. Inventory model I: periodic snapshots - example

- A snapshot at the end of each day: one row per product per store per day
- Product 1 is chicken soup (cost $2.50 and latest selling price $5.00 per can)

Store Inventory Snapshot Fact:

| Date Key | Product Key | Store Key | Quantity on Hand | Quantity Sold | Inventory Dollar Value at Cost | Inventory Dollar Value at Latest Selling Price |
|---|---|---|---|---|---|---|
| 20130101 | 1 | 1 | 120 | 30 | $300.00 | $600.00 |
| 20130101 | 1 | 2 | 80 | 20 | $200.00 | $400.00 |
| 20130102 | 1 | 1 | 100 | 20 | $250.00 | $500.00 |
| 20130102 | 1 | 2 | 60 | 20 | $150.00 | $300.00 |

Summing the facts:

| Fact | Summed over the stores (2013-01-02) | Summed over the dates (store 1) | So the fact is |
|---|---|---|---|
| Quantity on Hand | 100 + 60 = 160 cans in the stores Makes sense | 120 + 100 = 220 cans No: the store never had 220 cans | Semiadditive |
| Quantity Sold | 20 + 20 = 40 cans sold that day Makes sense | 30 + 20 = 50 cans sold in the two days Makes sense | Fully additive |

## 19. Inventory model II: transactions

- Granularity: One record/row for each transaction made
- Detailed, but can be very cumbersome to answer broad analytical questions
- If performance measurements have different granularity or dimensions, they should be recorded in different fact tables (e.g., average number of days a product is in inventory)

![The Warehouse Inventory Transaction Fact table with Date Key, Product Key, Warehouse Key and Inventory Transaction Type Key (all FK), Inventory Transaction Number (DD) and Inventory Transaction Dollar Amount. Its keys link to the Date Dimension, the Warehouse Dimension (Warehouse Key, Number, Name, Address, City, City-State, State, ZIP, Zone and Total Square Footage), the Product Dimension and the Inventory Transaction Type Dimension (Inventory Transaction Type Key, Description and Group)](Dimensional modeling case studies_img/s19_13.svg)

Examples of transaction types

- Receive a product from a manufacturer
- Package product for shipment
- Ship product to customer
- Receive product from customer
- Return product to inventory from customer return

## 20. Inventory model II: transactions - example

- The warehouse receives 100 cans of chicken soup (product 1, cost $2.50 per can) from the manufacturer on 2013-01-01 and ships 50 of them to a customer on 2013-01-03: two transactions, two rows
- Each transaction moves the inventory up or down: the receipt adds $250.00, the shipment takes away $125.00 (a negative amount)

Warehouse Inventory Transaction Fact:

| Date Key | Product Key | Warehouse Key | Inventory Transaction Type Key | Inventory Transaction Number (DD) | Inventory Transaction Dollar Amount |
|---|---|---|---|---|---|
| 20130101 | 1 | 1 | 1 | 5001 | $250.00 |
| 20130103 | 1 | 1 | 3 | 5002 | −$125.00 |

Inventory Transaction Type Dimension (yellow: the rows the two transactions point to):

| Inventory Transaction Type Key | Inventory Transaction Type Description | Inventory Transaction Type Group |
|---|---|---|
| 1 | Receive product from manufacturer | Inbound |
| 2 | Package product for shipment | Internal |
| 3 | Ship product to customer | Outbound |
| … | … | … |

## 21. Inventory model III: accumulating snapshots

- Granularity: One row for each item (e.g., product serial number or lot number) being processed in a well-defined and known number of steps

![The Inventory Receipt Accumulating Fact table with Product Lot Receipt Number (DD); the foreign keys Date Received Key, Date Inspected Key, Date Bin Placement Key, Date Initial Shipment Key and Date Last Shipment Key to five date dimensions, and Product Key, Warehouse Key and Vendor Key to the Product, Warehouse and Vendor Dimensions; then the facts Quantity Received, Quantity Inspected, Quantity Returned to Vendor, Quantity Placed in Bin, Quantity Shipped to Customer, Quantity Returned by Customer, Quantity Returned to Inventory, Quantity Damaged, Receipt to Inspected Lag, Receipt to Bin Placement Lag, Receipt to Initial Shipment Lag and Initial to Last Shipment Lag (framed)](Dimensional modeling case studies_img/s21_14.svg)

Each step in the process has its own column

## 22. Inventory model III: accumulating snapshots - example

Fact row inserted when lot received: (hover over the column names)

| Lot Receipt Number Lot Receipt Number The number the warehouse gives a lot (one delivery of a product from a vendor) when it receives it A degenerate dimension: it identifies the lot, and the table has one row per lot | Date Received Key Date Received Key Foreign key to the Date Dimension: the date the lot was received (step 1), set when the row is inserted The key is the date as a number: 20130101 is 2013-01-01 | Date Inspected Key Date Inspected Key Foreign key to the Date Dimension: the date the lot was inspected (step 2) -1 (the “not happened yet” row of the Date Dimension) until the inspection, when the row is updated | Date Bin Placement Key Date Bin Placement Key Foreign key to the Date Dimension: the date the lot was placed in its bin in the warehouse (step 3) -1 until the lot is placed in its bin, when the row is updated | Product Key Product Key Foreign key to the Product Dimension: the product the lot consists of | Quantity Received Quantity Received A fact: the number of units of the product in the lot (here 100) | Receipt to Inspected Lag Receipt to Inspected Lag A fact: the number of days from receiving the lot to inspecting it (here January 3 – January 1 = 2 days) Empty (NULL) until the lot is inspected | Receipt to Bin Placement Lag Receipt to Bin Placement Lag A fact: the number of days from receiving the lot to placing it in its bin (here January 4 – January 1 = 3 days) Empty (NULL) until the lot is placed in its bin |
|---|---|---|---|---|---|---|---|
| 101 | 20130101 | -1 | -1 | 1 | 100 |  |  |

Receiving 100 units of the product

Fact row updated when lot inspected:

| Lot Receipt Number | Date Received Key | Date Inspected Key | Date Bin Placement Key | Product Key | Quantity Received | Receipt to Inspected Lag | Receipt to Bin Placement Lag |
|---|---|---|---|---|---|---|---|
| 101 | 20130101 | 20130103 | -1 | 1 | 100 | 2 |  |

2 days passed between receiving the lot and inspecting it (second step in process)

Fact row updated when lot placed in bin:

| Lot Receipt Number | Date Received Key | Date Inspected Key | Date Bin Placement Key | Product Key | Quantity Received | Receipt to Inspected Lag | Receipt to Bin Placement Lag |
|---|---|---|---|---|---|---|---|
| 101 | 20130101 | 20130103 | 20130104 | 1 | 100 | 2 | 3 |

3 days passed between receiving the lot and placing it in its bin (third step in process)

The row is updated each time the lot completes a step (yellow: the values the update changes). Date key `-1`: the step has not happened yet (a row in the date dimension, as in Database Theory II: foreign keys should not be NULL). An empty lag is NULL, which is fine for a fact: SUM and AVG skip NULLs, but they would count a placeholder like -99

## 23. Complementary fact tables

- We can use several types of fact tables to complement each other
- For example, a transaction fact table can provide detailed granularity, while periodic snapshot can give easy access to broader metrics
- We can write rows in the periodic fact table by using (complex) queries from the transaction fact table
- We accept data redundancy between multiple fact tables to benefit from both easy reporting and access to fine-grained information
- *It is essential to strive for shared dimensions*; this greatly facilitates data integration across the business

![Three fact tables share dimensions: Retail Sales Transaction Facts link to the Store, Date, Promotion and Product Dimensions, Retail Inventory Snapshot Facts to the Store, Date and Product Dimensions, and Warehouse Inventory Transaction Facts to the Date, Product and Warehouse Dimensions](Dimensional modeling case studies_img/s23_15.svg)

## 24. Enterprise data warehouse bus architecture

- Seeking to establish dimensions that can be shared across all fact tables in the business
  - Also called shared/conformed/reference/common/master dimensions
- Shared dimensions facilitate data integration and make it easy to “plug in” new fact tables
- Allows connecting fact tables “through” the shared dimension(s)

![A computer's motherboard seen from the side, with rows of expansion slots of the PC bus](Dimensional modeling case studies_img/s24_16.jpg)

A PC Bus refers to the hardware providing data transfer between computer components (e.g., CPU, memory, and keyboard). Bus comes from the Latin “omnibus” meaning “for all”.

| Business Processes | Common Dimensions |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|
| Date | Product | Warehouse | Store | Promotion | Customer | Employee |  |
| Issue Purchase Orders | X | X | X |  |  |  |  |
| Receive Warehouse Deliveries | X | X | X |  |  |  | X |
| Warehouse Inventory | X | X | X |  |  |  |  |
| Receive Store Deliveries | X | X | X | X |  |  | X |
| Store Inventory | X | X |  | X |  |  |  |
| Retail Sales | X | X |  | X | X | X | X |
| Retail Sales Forecast | X | X |  | X |  |  |  |
| Retail Promotion Tracking | X | X |  | X | X |  |  |
| Customer Returns | X | X |  | X | X | X | X |
| Returns to Vendor | X | X |  | X |  |  | X |
| Frequent Shopper Sign-Ups | X |  |  | X |  | X | X |

Enterprise data warehouse bus matrix

## 25. Procurement

- Procurement refers to the process of finding, acquiring, and buying goods, services, or works from an external source
- We will focus on the buying of goods on existing contracts

## 26. Procurement transaction fact table

![The Procurement Transaction Fact table with Procurement Transaction Date Key, Product Key, Vendor Key, Contract Terms Key and Procurement Transaction Type Key (all FK), Contract Number (DD), Procurement Transaction Quantity and Procurement Transaction Dollar Amount. Its keys link to the Date Dimension, the Vendor Dimension (Vendor Key, Name, Street Address, City, City-State, ZIP-Postal Code, State-Province, Country, Status, Minority Ownership Flag and Corporate Parent), the Product Dimension, the Contract Terms Dimension (Contract Terms Key, Description and Type) and the Procurement Transaction Type Dimension (Procurement Transaction Type Key, Description and Category)](Dimensional modeling case studies_img/s26_17.svg)

- *Contract Number (DD)*: a degenerate dimension; can help identify transactions done under the same contract
- The table *Procurement Transaction Type Dimension* can be used to identify transaction types such as purchase orders, products received, etc.

## 27. Single versus multiple fact tables

| Business Processes | Atomic Granularity | Metrics | Dimensions |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|
| Date | Product | Vendor | Contract Terms | Employee | Warehouse | Carrier |  |  |  |
| Purchase Requisitions | 1 row per requisition line | Requisition Quantity & Dollars | X | X | X | X | X |  |  |
| Purchase Orders | 1 row per PO line | PO Quantity & Dollars | X | X | X | X | X | X | X |
| Shipping Notifications | 1 row per shipping notice line | Shipped Quantity | X | X | X |  | X | X | X |
| Warehouse Receipts | 1 row per receipt line | Received Quantity | X | X | X |  | X | X | X |
| Vendor Invoices | 1 row per invoice line | Invoice Quantity & Dollars | X | X | X | X | X | X |  |
| Vendor Payments | 1 row per payment | Invoice, Discount & Net Payment Dollars | X | X | X | X |  | X |  |

Example of bus matrix rows for procurement processes

The processes differ in granularity, metrics and dimensions: one fact table per process (next slide) instead of one procurement transaction fact table

## 28. Identified fact tables based on bus matrix

Requests from employees to buy products

Orders placed with vendors, with quantity and price

Vendors’ notices that the goods are shipped

Goods received in the warehouse from the vendors

Payments to vendors for their invoices, with any discount

![The dimensions Date, Vendor, Employee, Carrier, Product, Contract Terms and Warehouse, and five fact tables. Purchase Requisition Fact: Purchase Requisition Date Key, Product Key, Vendor Key, Contract Terms Key, Employee Requested By Key, Contract Number, Purchase Requisition Number, Purchase Requisition Quantity and Dollar Amount. Purchase Order Fact: Purchase Order Date Key, Requested By Date Key, Product Key, Vendor Key, Contract Terms Key, Warehouse Key, Carrier Key, Employee Ordered By Key, Employee Purchase Agent Key, Contract Number, Purchase Requisition Number, Purchase Order Number, Purchase Order Quantity and Dollar Amount. Shipping Notices Fact: Shipping Notification Date Key, Estimated Arrival Date Key, Requested By Date Key, Product Key, Vendor Key, Warehouse Key, Carrier Key, Employee Ordered By Key, Purchase Order Number, Shipping Notification Number and Shipped Quantity. Warehouse Receipts Fact: Warehouse Receipt Date Key, Requested By Date Key, Product Key, Vendor Key, Warehouse Key, Carrier Key, Employee Ordered By Key, Employee Received By Key, Purchase Order Number, Shipping Notification Number, Warehouse Receipt Number and Received Quantity. Vendor Payment Fact: Vendor Payment Date Key, Product Key, Vendor Key, Warehouse Key, Contract Terms Key, Contract Number, Payment Check Number, Vendor Invoice Dollar Amount, Vendor Discount Dollar Amount and Vendor Net Payment Dollar Amount](Dimensional modeling case studies_img/s28_18.svg)

## 29. Supplementing with accumulating snapshot schema

![The Procurement Pipeline Fact table: the foreign keys Purchase Order Date Key, Requested By Date Key, Warehouse Receipt Date Key, Vendor Invoice Date Key, Vendor Payment Date Key, Product Key, Vendor Key, Contract Terms Key, Employee Ordered By Key, Warehouse Key and Carrier Key, each linked to its dimension; the degenerate dimensions Contract Number, Purchase Order Number, Warehouse Receipt Number, Vendor Invoice Number and Payment Check Number; the facts Purchase Order Quantity and Dollar Amount, Shipped Quantity, Received Quantity, Vendor Invoice, Discount and Net Payment Dollar Amounts; and the lags PO to Requested By Date, PO to Receipt Date, Requested By to Receipt Date, Receipt to Payment Date and Invoice to Payment Date](Dimensional modeling case studies_img/s29_19.svg)

Accumulating snapshots can be used as a supplement if the business wishes to monitor a well-defined process containing distinct steps

Procurement Pipeline Fact (example row, a few of its columns):
(hover over the underlined names)

| Column | Kind | Value |
|---|---|---|
| Purchase Order Number Purchase Order Number The number of the purchase order: a degenerate dimension The row follows one order line through the whole pipeline, from the order to the payment | DD | 7001 |
| Product Key | FK | 1 |
| Purchase Order Date Key | FK | 20130110 |
| Requested By Date Key Requested By Date Key Foreign key to the Date Dimension: the date by which the goods should be in the warehouse, as asked for in the order | FK | 20130120 |
| Warehouse Receipt Date Key | FK | 20130122 |
| Vendor Payment Date Key Vendor Payment Date Key Foreign key to the Date Dimension: the date the vendor was paid -1 (the “not happened yet” row of the Date Dimension) until the payment, when the row is updated | FK | -1 |
| Purchase Order Quantity | Fact | 1,000 |
| Received Quantity | Fact | 1,000 |
| Purchase Order Dollar Amount | Fact | $2,500.00 |
| PO to Receipt Date Lag PO to Receipt Date Lag PO = purchase order A fact: the number of days from the purchase order date to the receipt in the warehouse (here January 22 – January 10 = 12 days) | Fact | 12 |
| Requested By to Receipt Date Lag Requested By to Receipt Date Lag A fact: the number of days from the requested-by date to the receipt (here January 22 – January 20 = 2): the goods came 2 days late A negative lag means the goods came early | Fact | 2 |
| Receipt to Payment Date Lag Receipt to Payment Date Lag A fact: the number of days from the receipt in the warehouse to our payment to the vendor Empty (NULL) until the vendor is paid | Fact |  |

The goods are received but not yet paid (-1 and the empty lag). The row is updated when the vendor is paid

## 30. Slowly changing dimensions in procurement

- Procurement is analyzed over long periods (e.g., spend per vendor per year), while the dimensions change
  - Vendors change name, status, or corporate parent
  - Products move to another department, and contract terms are renegotiated
- For each attribute: keep the history (SCD type 2, “as was”) or only the current value (SCD type 1, “as is”), see Database Theory III
- Sometimes both are needed in the same dimension, as in the example on the next slide:
  - A product moves to another department: type 2, so its earlier sales still count for the old department
  - A wrong introduction date of the product is simply corrected: type 1
- Next we will see examples of mixing SCD types 1 and 2, and SCD types 4 and 7

## 31. Mixing SCD type 1 and 2

- Our Product Dimension: what we know about each product we sell and buy
- Department Name: the area of our stores with the same type of products (the same departments in all stores). Moving IntelliKidz from the Education to the Strategy department puts it in front of other customers, to boost sales

Original row in Product dimension:

| Product Key | SKU (NK) | Product Description | Department Name | Introduction Date | … | Row Effective Date | Row Expiration Date | Current Row Indicator |
|---|---|---|---|---|---|---|---|---|
| 12345 | ABC922-Z | IntelliKidz | Education | 2012-12-15 | … | 2012-01-01 | 9999-12-31 | Current |

Rows in Product dimension following type 2 change to Department Name and type 1 change to Introduction Date:

| Product Key | SKU (NK) | Product Description | Department Name | Introduction Date | … | Row Effective Date | Row Expiration Date | Current Row Indicator |
|---|---|---|---|---|---|---|---|---|
| 12345 | ABC922-Z | IntelliKidz | Education | 2012-01-01 | … | 2012-01-01 | 2013-01-31 | Expired |
| 25984 | ABC922-Z | IntelliKidz | Strategy | 2012-01-01 | … | 2013-02-01 | 9999-12-31 | Current |

Follows Type 2 change (create new row)

Follows Type 1 change (overwrite)

## 32. Vendor dimension: SCD type 4 – band-valued mini-dimension

Two ways to model the Vendor Dimension when its attributes change: SCD type 4 (this slide) or SCD type 7 (next slide)

![The Procurement Transaction Fact has Date Key, Vendor Key and Vendor Performance Key (all FK), more foreign keys and the facts. Vendor Key links to the Vendor Dimension (Vendor Key (PK), Vendor Name, Vendor City, Vendor Country, Vendor Status, Vendor Corporate Parent and more), and Vendor Performance Key to the Vendor Performance Dimension (Vendor Performance Key (PK), On-Time Delivery Band, Quality Score Band, Annual Spend Band)](Dimensional modeling case studies_img/s32_20.svg)

Procurement Transaction Fact (snippet): two purchases from vendor 7

| Date Key | Vendor Key | Vendor Performance Key | … | Procurement Transaction Dollar Amount |
|---|---|---|---|---|
| 20130115 | 7 | 14 | … | $2,500.00 |
| 20130612 | 7 | 26 | … | $3,000.00 |

Vendor Performance Dimension (all 3 × 3 × 3 = 27 combinations of the bands):

| Vendor Performance Key | On-Time Delivery Band | Quality Score Band | Annual Spend Band |
|---|---|---|---|
| 1 | Below 80% | Low | Below $100,000 |
| 2 | Below 80% | Low | $100,000–499,999 |
| 3 | Below 80% | Low | $500,000 or more |
| … | … | … | … |
| 14 | 80–95% | Medium | $100,000–499,999 |
| … | … | … | … |
| 26 | Above 95% | High | $100,000–499,999 |
| 27 | Above 95% | High | $500,000 or more |

- The vendor ratings change often (e.g., monthly): as type 2 attributes in the Vendor Dimension, each vendor would get a new row every month
- The mini-dimension has a fixed number of rows (one per combination of bands), however many vendors we have, and each fact row keeps the vendor’s profile when the purchase was made: vendor 7 got better from January (14) to June (26)
- We lose some information (bands instead of exact values), so choose the bands and attributes with care

## 33. Vendor dimension: SCD type 7

The other way: a type 2 Vendor Dimension (history) and a type 1 Current Vendor Dimension (current values), with both keys in the fact table. Our vendor Nordic Soups is taken over by Beta Group on 2013-06-01:

Procurement Transaction Fact (snippet):

| Date Key | Vendor Key | Durable Vendor Key | … | Procurement Transaction Dollar Amount |
|---|---|---|---|---|
| 20130315 | 101 | 7 | … | $2,500.00 |
| 20130912 | 102 | 7 | … | $3,000.00 |

Current Vendor Dimension (type 1):

| Durable Vendor Key | Vendor Name | Corporate Parent |
|---|---|---|
| 7 | Nordic Soups | Beta Group |

Vendor Dimension (type 2):

| Vendor Key | Durable Vendor Key | Vendor Name | Corporate Parent | Row Effective Date | Row Expiration Date | Current Row Indicator |
|---|---|---|---|---|---|---|
| 101 | 7 | Nordic Soups | Alpha Foods | 2012-01-01 | 2013-05-31 | Expired |
| 102 | 7 | Nordic Soups | Beta Group | 2013-06-01 | 9999-12-31 | Current |

- Vendor Key: a new value with each new row (type 2). Durable Vendor Key: always the same for the vendor
- “As was”: join on Vendor Key to the Vendor Dimension: $2,500 for Alpha Foods (before the takeover) and $3,000 for Beta Group
- “As is”: join on Durable Vendor Key to the Current Vendor Dimension: all $5,500 for Beta Group, e.g., when we negotiate a volume discount with the whole group
