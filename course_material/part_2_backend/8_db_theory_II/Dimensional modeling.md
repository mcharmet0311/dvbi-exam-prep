# Dimensional modeling

_Source: Dimensional modeling.html — 34 slides_

## 1. Dimensional modeling

## 2. Overview

1. Introduction
2. Facts
3. Dimensions
4. Schemas
5. ER vs. DM
6. Advanced dimensions and facts

## 3. Introduction to dimensional modeling

- Purpose of dimensional modeling: Enable BI reporting, analysis, and query
- Key concepts: Facts and dimensions

![A dimensional model: the fact table Tbl_Fact_Store_Sales with the foreign keys SK_Store_ID, SK_Item_ID, SK_Date_ID, SK_Customer_ID and SK_Buyer_ID in the middle. Each foreign key is linked (many to one) to the primary key of its dimension: Tbl_Dim_Store, Tbl_Dim_Customer and Tbl_Dim_Buyer on the left, Tbl_Dim_Item and Tbl_Dim_Date on the right](Dimensional modeling_img/s03_1.svg)

## 4. Facts

- Measure a business activity (e.g. sales or inventory)
- Generally numeric
- Fact table can become very large
- Fact tables have two main types of columns: Keys and measures
- Measures in fact tables should be clearly defined
  - Different business units might have different definitions of measures (e.g. sales cost might be defined differently between the sales group and marketing group)

## 5. Fact table keys

- The key columns are a group of foreign keys that point to the primary keys of dimensional tables
- It is best practice not to let the foreign keys contain null values
- Many-to-one relation between the fact table and dimensions (many fact rows can point to the same dimension row)
- Primary key of fact table is often a compound/concatenated key
  - A compound key is a composite key where each individual attribute is a foreign key
- The rows of the fact table are therefore often identified by a combination of columns

## 6. Fact table compound key

![The fact table Fact_OnlineSales in the middle: the foreign keys DateKey, StoreKey, ProductKey and CustomerKey in red form its compound primary key, and PromotionKey and CurrencyKey in blue are further foreign keys. It is connected to the dimensions DimProduct, DimCustomer, DimStore, DimDate, DimCurrency and DimPromotion](Dimensional modeling_img/s06_2.jpg)

## 7. Fact table - including degenerate dimension

- If we cannot identify rows uniquely by foreign keys: We can include a degenerate dimension
- A degenerate dimension is an attribute in the fact table that does not have its own dimension
- A degenerate dimension could potentially come from the operational system

![The fact table FactOnlineSalesV with the foreign keys DateKey, StoreKey, ProductKey, PromotionKey, CurrencyKey and CustomerKey in red and the degenerate dimension SalesOrderNumber, connected to the dimensions DimStore, DimCustomer, DimDate, DimPromotion, DimCurrency and DimProduct](Dimensional modeling_img/s07_3.jpg)

## 8. Fact table - create surrogate key

- Instead of using a key from the operational system we can include a surrogate key
- The only purpose of a surrogate key is to identify rows and is not meaningful outside the dimensional model
- In PostgreSQL we can use the SERIAL data type to automatically create new values in the attribute holding the surrogate key

![The fact table FactOnlineSales with the surrogate key OnlineSalesKey as its primary key, above the foreign keys DateKey, StoreKey, ProductKey, PromotionKey, CurrencyKey and CustomerKey, connected to the dimensions DimStore, DimCustomer, DimDate, DimPromotion, DimCurrency and DimProduct](Dimensional modeling_img/s08_4.png)

## 9. Fact table measures

- Contain the actual measures of an activity (e.g. sales revenue or total cost)
- All measures are related to a specific event (e.g. sales or invoices)
- Grain of measurement: level of detail of the measurement (e.g. each product sold in a sale)
- Best practice to store lowest possible grain (in general avoid summarized data)

![The fact table Fact_OnlineSales: the primary key columns DateKey, StoreKey, ProductKey, CustomerKey, SalesOrderNumber and SalesOrderLineNumber, then CurrencyKey and PromotionKey. A red frame marks the measures SalesQuantity, SalesAmount, ReturnQuantity, ReturnAmount, DiscountQuantity, DiscountAmount and TotalCost; below them follow UnitCost, UnitPrice, DW_ETLLoadID, DW_LoadDate and DW_UpdateDate](Dimensional modeling_img/s09_5.svg)

## 10. Types of facts

- Additive facts
  - Can be added across all dimensions
  - E.g. number of products sold (can be added across customer, store, and date - if these are all the dimensions)
- Semiadditive facts
  - Can be added across some dimensions but not others
    - E.g. inventory levels cannot be meaningfully added over all dates
- Nonadditive facts
  - Cannot be added across any dimensions
    - E.g. temperatures are not meaningful to add across e.g. dates or locations

## 11. Types of fact tables

- Transaction fact tables
  - Record business event, one record at a time (e.g. each transaction made on an account balance)
| | transaction_id | date_key | account_key | amount |
|---|---|---|---|---|
| 1 | 50817 | 20261001 | 12 | 2500.00 |
| 2 | 50818 | 20261001 | 12 | -45.90 |
| 3 | 50822 | 20261002 | 37 | -300.00 |
- Periodic snapshot fact tables
  - Each row represents a fact at a specific point in time (e.g. account balance at the end of the month)
| | date_key | account_key | balance |
|---|---|---|---|
| 1 | 20260930 | 12 | 8420.15 |
| 2 | 20260930 | 37 | 1250.00 |
| 3 | 20261031 | 12 | 10874.25 |
| 4 | 20261031 | 37 | 950.00 |
- Accumulating snapshot fact tables
  - All records of events stored in a single row by using multiple columns (e.g. dates for order placement, credit card payment, shipment, and delivery)
| | order_number | order_date_key | payment_date_key | shipment_date_key | delivery_date_key | amount |
|---|---|---|---|---|---|---|
| 1 | SO-1041 | 20261001 | 20261001 | 20261003 | 20261006 | 349.00 |
| 2 | SO-1042 | 20261002 | 20261002 | 20261005 | -1 | 1299.00 |
| 3 | SO-1043 | 20261005 | -1 | -1 | -1 | 89.50 |
`-1`: the step has not happened yet (a row in the date dimension, as the keys should not be NULL)

## 12. Dimensions

- Defines the context of the facts (who, what, where, and why)
- Dimensions are descriptive
- Storing context information (e.g. products or employees) in a dimension avoids repeating that information unnecessarily often in a table and saves storage space
- Allows altering the dimensional attributes without changing the fact table
- Easily see what attributes we can filter and analyze on

## 13. Dimensions

- To be useful dimensional attributes need to be
  - Descriptive so they are easy to understand
  - Complete (no missing values)
  - Consistent - one spelling and format per value
  - Valid

![The dimension DimProduct with the primary key ProductKey and the attributes ProductAlternateKey, WeightUnitMeasureCode, SizeUnitMeasureCode, EnglishProductName, StandardCost, FinishedGoodsFlag, Color, SafetyStockLevel, ReorderPoint, ListPrice, Size and SizeRange](Dimensional modeling_img/s13_6.jpg)

## 14. Dimensions Hierarchy

- Dimensions often have hierarchies that reflect the business analysis needs
- Hierarchies are one-to-many relationships
- Make it easier to e.g. drill up and down when investigating the data
- Allows easier aggregating across the hierarchy

![The dimension DimGeography with the primary key GeographyKey. A red frame marks the hierarchy PostalCode, City, StateProvinceCode, StateProvinceName and CountryRegionCode](Dimensional modeling_img/s14_7.jpg)

|  | geography_key | postal_code | city | state_province_code | state_province_name | country_region_code |
|---|---|---|---|---|---|---|
| 1 | 1 | 8000 | Aarhus | DK-82 | Region Midtjylland | DK |
| 2 | 2 | 8200 | Aarhus | DK-82 | Region Midtjylland | DK |
| 3 | 3 | 8600 | Silkeborg | DK-82 | Region Midtjylland | DK |
| 4 | 4 | 5000 | Odense | DK-83 | Region Syddanmark | DK |
| 5 | 5 | 2100 | København | DK-84 | Region Hovedstaden | DK |
| 6 | 6 | 24937 | Flensburg | DE-SH | Schleswig-Holstein | DE |

Each country has many regions, each region many cities, and each city many postal codes

## 15. Dimensions and primary keys

- In the dimensions only a single column holds the primary key (in contrast to the fact table)

![The dimensions DimProduct and DimGeography: in each a single column holds the primary key, ProductKey and GeographyKey, framed in red](Dimensional modeling_img/s15_8.jpg)

## 16. Dimensions - surrogate primary keys

- Best practice to use surrogate keys as primary keys in the dimensions
- Exception: the date dimension, where the surrogate key is usually a meaningful integer (YYYYMMDD)
- Even if a primary key exists from an ER model, then it is best practice to let that be an alternate keyAlternate key (AK), from Database theory I A candidate key not selected as the primary key Candidate key: attribute or group of attributes that uniquely identifies each instance of an entity E.g. in SalesOrderHeader, SalesOrderID is the primary key and SalesOrderNumber an alternate key in the dimension and instead use a surrogate primary key
- Include the source system primary key (also called the source system natural key)
- In case of several source systems (natural keys) add an attribute that identifies the source system

## 17. Dimensions - surrogate primary keys

![The dimension Dim_Customers: its primary key (PK) CustomerSK is a surrogate key. SOR_NK (System Of Record: identifies the source system) and CustomerNK (the natural key) form a multipart alternate key (U1). Then follow Title, FirstName, MiddleName and LastName](Dimensional modeling_img/s17_9.png)

|  | customer_sk | sor_nk | customer_nk | title | first_name | middle_name | last_name |
|---|---|---|---|---|---|---|---|
| 1 | 1 | CRM | 1001 | Mr. | Anders | Bach | Madsen |
| 2 | 2 | CRM | 1002 | Ms. | Birgit | Lund | Hansen |
| 3 | 3 | WEB | 1001 | Ms. | Anne | Holm | Kristiansen |
| 4 | 4 | WEB | 1002 | Mr. | Jens | Due | Nielsen |

customer_nk 1001 is in both source systems: only sor_nk and customer_nk together (the alternate key) are unique

## 18. Dimensions - smart keys

- Sometimes operational or transactional systems identify, e.g. products, using smart keys
- Smart keys consist of alphanumeric strings which are divided into meaningful substrings e.g.

HW2Manufacturing plant `HW2` designates the plant where the product was made_HHD8WMaterials used `HHD8W` designates the materials the product is made of_H10L20D05W1002Dimensions and weight `H10L20D05W1002` designates the size and weight of the product E.g. `H10` = height 10, `L20` = length 20, `D05` = depth 5 and `W1002` = weight 1002

(hover over the parts of the key to see what they mean)

- A lot of information in each string
- Smart keys can result in inconsistencies over time and if multiple operational systems are used
- Better to use surrogate keys

## 19. Dimensions - NOT NULL values

- Null values in the fact table’s foreign keys can lead to misleading analysis results
- Potential way for handling missing, invalid, or other types of problematic values:
  - Create rows in dimensions that indicate if values are unknown, missing, or invalid. One can use negative integer key values to indicate problematic measurements: For example, missing key values could be coded -888 and invalid values could be -999
  - Ensure such coding is standard across the dimensions

Fact table `fact_sales` (snippet)

|  | order_number | customer_key | amount |
|---|---|---|---|
| 1 | SO-2001 | 3 | 120.00 |
| 2 | SO-2002 | -888 | 75.50 |
| 3 | SO-2003 | -999 | 230.00 |
| 4 | SO-2004 | 4 | 49.95 |

Dimension `dim_customer` (snippet)

|  | customer_key | customer_name |
|---|---|---|
| 1 | -999 | Invalid: the customer ID in the source is not valid |
| 2 | -888 | Missing: the source has no customer for the sale |
| 3 | 3 | Anders Madsen |
| 4 | 4 | Birgit Hansen |

Every sale finds its row in the dimension, so a join keeps all sales: the problem rows show up as Missing or Invalid instead of being dropped

## 20. Schemas

- Three types of schema
  - Star schema
  - Snowflake schema
  - Multidimensional schema (a different storage technology)

## 21. Star Schema

- Fact table is normalized and dimensions are denormalized (if 3NF was used each dimension would have been spread out across many tables)
- Easier to query and use by business people and has good performance

![Star schema: the fact table Fact_InternetSales with ProductKey, OrderDateKey, CustomerKey, SalesTerritoryKey, CurrencyKey and PromotionKey in the middle, with arrows to the dimensions DimProduct, DimCustomer, DimDate, DimCurrency, DimSalesTerritory and DimPromotion around it](Dimensional modeling_img/s21_10.jpg)

## 22. Snowflake Schema

- Similar to star schema but normalizes hierarchies within a particular dimension
- Fact table has a foreign key to the lowest level of the dimensional hierarchy
- In general discouraged because business persons find them more difficult to use

![Snowflake schema: the fact table FactInternetSales has the foreign key ProductKey to DimProduct, which has the foreign key ProductSubcategoryKey to DimProductSubcategory, which has the foreign key ProductCategoryKey to DimProductCategory](Dimensional modeling_img/s22_11.jpg)

Follow the highlighted keys from a sale up to its category

`dim_product_category`

|  | category_key | category_name |
|---|---|---|
| 1 | 1 | Bikes |
| 2 | 4 | Accessories |

`dim_product_subcategory`

|  | subcategory_key | subcategory_name | category_key |
|---|---|---|---|
| 1 | 2 | Road Bikes | 1 |
| 2 | 31 | Helmets | 4 |

`dim_product`

|  | product_key | product_name | subcategory_key |
|---|---|---|---|
| 1 | 310 | Road-150 Red, 62 | 2 |
| 2 | 480 | Sport-100 Helmet, Red | 31 |

`fact_internet_sales`

|  | product_key | order_date_key | sales_amount |
|---|---|---|---|
| 1 | 310 | 20261003 | 3578.27 |
| 2 | 480 | 20261003 | 34.99 |

## 23. Multidimensional schema

- Has dimensional attributes as e.g. product, date, and geography (can have many more)
- Each cell in the cube is a measure
- In contrast to relational databases (relying on SQL and structural standards) the structures of multidimensional databases vary widely and are proprietary

![An OLAP cube with the dimensions Product (Bikes, Clothing, Accessories) down the front, Date (Q1 to Q4 of 2026) across the front and Geography (Denmark, Germany, Sweden) into the depth. Each cell holds the sales for one product, quarter and country; the front layer (Denmark) shows its values in 1000 DKK. The cell for Bikes in Q3 in Denmark is highlighted: 41.3](Dimensional modeling_img/s23_12.svg)

## 24. Multidimensional schema

- Allow drilling up and down in hierarchy and summarizing data along dimensions
- Facts, dimensions, hierarchies etc. are defined in the metadata repository
- Can be seen as a multidimensional cube with facts identified from given values of each dimension

## 25. Multifact star models

- Enterprises require multiple facts
- Conformed dimensions: Dimensions shared by multiple fact tables
- Using conformed dimensions across facts makes the data consistent

![Two fact tables, Tbl_Fact_Store_Sales and Tbl_Fact_Store_Inventory, in the middle. Both are connected to the dimensions Tbl_Dim_Item, Tbl_Dim_Date and Tbl_Dim_Buyer on the right; the sales facts are also connected to Tbl_Dim_Customer and the inventory facts to Tbl_Dim_Store on the left. Red frames group the dimensions on each side](Dimensional modeling_img/s25_13.jpg)

## 26. Multifact star models - example

tbl_fact_store_sales

|  | sk_item_id | sk_date_id | sk_customer_id | sales_amount |
|---|---|---|---|---|
| 1 | 101 | 20261005 | 501 | 89.95 |
| 2 | 103 | 20261005 | 502 | 19.50 |
| 3 | 101 | 20261006 | 502 | 89.95 |

tbl_fact_store_inventory

|  | sk_date_id | sk_item_id | sk_store_id | quantity_on_hand |
|---|---|---|---|---|
| 1 | 20261005 | 101 | 1 | 42 |
| 2 | 20261005 | 103 | 1 | 120 |
| 3 | 20261006 | 101 | 1 | 41 |

tbl_dim_customer

|  | sk_customer_id | customer_name |
|---|---|---|
| 1 | 501 | Anders Madsen |
| 2 | 502 | Birgit Hansen |

tbl_dim_item

|  | sk_item_id | item_name |
|---|---|---|
| 1 | 101 | Coffee beans 1 kg |
| 2 | 103 | Oat milk 1 l |

tbl_dim_date

|  | sk_date_id | full_date | weekday |
|---|---|---|---|
| 1 | 20261005 | 2026-10-05 | Monday |
| 2 | 20261006 | 2026-10-06 | Tuesday |

tbl_dim_store

|  | sk_store_id | store_name |
|---|---|---|
| 1 | 1 | Aarhus C |
| 2 | 2 | Odense C |

Item and date are conformed dimensions: both fact tables point to the same rows (e.g. item 101). Customer is used only by the sales facts, store only by the inventory facts

## 27. ER vs. dimensional modeling

- Using dimensional models in BI
  - Standard for BI
  - Require more storage space (increased redundancy)
  - Generally increased query performance
  - Consolidate inconsistent data (often use data from many different systems)
  - More maintenance
- Using entity-relationship (ER) data models in operational systems
  - Standard for operational systems
  - Efficient storage use (minimal redundancy)
  - Eliminate inconsistent data
  - Less maintenance

## 28. Purpose of dimensional modeling

Well suited to generating the information important for the business people

![A BI report built on a dimensional model, with the charts and tables Top Salespeople, Top Resellers, Reseller $ by Country and Reseller Business Type. Labels mark the dimensions (salespeople, resellers, countries and years, business types) and the facts (the sales amounts)](Dimensional modeling_img/s28_14.jpg)

## 29. Date dimension

- Almost all facts will have a related date associated
- No need to perform subsequent date operations and data is ready for e.g. filtering and grouping
- Use as conformed dimension to increase consistency

![The fact table Fact_Store_Sales has the foreign key Date_SK, which points to the primary key Date_SK of the dimension Dim_Date, an integer with format YYYYMMDD. Dim_Date holds Date_Value as an alternate key (date type format, used by ETL processes when updating the fact table) and columns such as Date_Desc, Calendar_Year_ID, Calendar_Qtr_ID, Calendar_Month_ID, Calendar_Week_ID, Day_Of_Week_Num, Fiscal_Year_ID, Fiscal_Qtr_ID, Julian_Day and Holiday_Ind](Dimensional modeling_img/s29_15.png)

## 30. Time dimension

- Typically not necessary to include time-of-day in analysis
- Two approaches for time-of-day
  - Store time-of-day in the fact table as a TIMESTAMP column alongside the date key
  - Time-of-day as a dimension
- Time periods
  - If time-of-day is stored as a dimension, include a column describing the time period (e.g. lunch period)
  - In fact tables without a time-of-day dimension create a value-band dimension with the time-of-day periods

## 31. Date and time dimensions - example

A sale gets its moment from two foreign keys: `date_sk` points to `dim_date` and `time_sk` to `dim_time`

`fact_store_sales`

|  | receipt_number | date_sk | time_sk | sales_amount |
|---|---|---|---|---|
| 1 | R-5001 | 20261005 | 805 | 42.50 |
| 2 | R-5002 | 20261005 | 1215 | 89.95 |
| 3 | R-5003 | 20261005 | 1240 | 19.50 |
| 4 | R-5004 | 20261006 | 1215 | 64.00 |

`dim_date`

|  | date_sk | date_value | weekday | month_name |
|---|---|---|---|---|
| 1 | 20261005 | 2026-10-05 | Monday | October |
| 2 | 20261006 | 2026-10-06 | Tuesday | October |

`dim_time`

|  | time_sk | time_value | hour | time_period |
|---|---|---|---|---|
| 1 | 805 | 08:05 | 8 | Morning |
| 2 | 1215 | 12:15 | 12 | Lunch |
| 3 | 1240 | 12:40 | 12 | Lunch |
| 4 | 1730 | 17:30 | 17 | After work |

`dim_time` has one row per time of day (e.g. per minute: 1440 rows), used on every date: R-5002 and R-5004 were sold at 12:15 on different days and point to the same row. With `time_period` we can e.g. compare lunch sales across days

## 32. Role-playing dimensions

- A role-playing dimension is a physical dimension being used in different business contexts (e.g. date dimensions associated with shipment and delivery date in accumulating snapshot fact table)
  - Multiple columns in fact tables are related with foreign keys to the same dimension
  - Two approaches for handling this:
    - Create virtual tables (*Views*) for each of the columns referencing the same dimension, and join each column in the fact table to its view
    - Use aliases in SQL statements: join the dimension once for each column, each time with its own alias

![The fact table FactInternetSales has three date keys, OrderDateKey, DueDateKey and ShipDateKey. Each is joined to its own view, vw_DimOrderDate, vw_DimDueDate and vw_DimShipDate, of the one dimension DimDate with the key DateKey](Dimensional modeling_img/s32_16.jpg)

## 33. Event tables (factless facts)

- Do not have a numeric value associated with them (therefore they are also called factless facts)
- Can use a dummy counter fact: an integer column that is always `1`, so SUM counts the events

![The event table StudentAttendance with Student_ID, Instructor_ID, Location_ID, Date_ID, Course_ID and ClassAttended, connected to the dimensions DimStudent, DimInstructor, DimLocation, DimDate and DimCourse. ClassAttended is a dummy counter: ClassAttended = 1](Dimensional modeling_img/s33_17.jpg)

## 34. Consolidated fact tables

- Consolidated fact tables combine different fact tables in order to facilitate reporting and analysis
- Ensure facts share conformed dimensions
- Ensure that facts have the same grain (typically by aggregating underlying fact tables)
- Best practice to maintain separate fact tables in DW and consolidated fact tables in the BI-related data stores

![The consolidated fact table Fact_SalesPerformance with the foreign keys ProductKey, CustomerKey, GeographyKey and MeasurementPeriod_DateKey to the dimensions Dim_Product, Dim_Customer, Dim_Geography and Dim_Date, and the facts ForecastedSales, ActualSales and ForecastVariance](Dimensional modeling_img/s34_18.jpg)
