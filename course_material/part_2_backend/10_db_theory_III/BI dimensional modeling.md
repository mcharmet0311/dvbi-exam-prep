# BI dimensional modeling

_Source: BI dimensional modeling.html — 31 slides_

## 1. BI dimensional modeling

## 2. Overview

1. Hierarchies and outrigger tables
2. Slowly changing dimensions
3. Other types of dimensions

## 3. Hierarchies

- Balanced (fixed) hierarchies
  - Dimensional branches have the same number of levels and have consistent depth
- Ragged hierarchies
  - Levels in the hierarchy are skipped for some branches
  - Two solutions: 1) Insert a default value indicator as e.g. ”Not applicable” or 2) Use the value in the level above the gap
- Unbalanced hierarchies
  - Dimensional branches have a varying number of levels and inconsistent depth
  - Still have consistent parent-child relationship

## 4. Working with variable-depth hierarchies

- Variable-depth hierarchy refers to both unbalanced and ragged hierarchies
- Two approaches to handling: 1) Recursive pointer, 2) Bridge table
- Recursive pointer
  - Embed parent-child relationship in the dimension itself
  - i.e. one column holds a foreign key to another column
  - Drawback: It is not easy for BI tools or standard SQL tools to navigate from top to bottom (further problems if the hierarchy is both ragged and unbalanced)

## 5. Recursive pointer

- A non-identifying, non-mandatory relationship where an entity is both parent and child
- An employee has a manager who is also an employee. A manager will be recorded in both the *Employee_Key* column and also in the *Manager_Key* column

![Recursive pointer: a table with the columns Employee_key (primary key), Manager_key (foreign key, with an arrow back to Employee_key) and First_name. Below it the example rows: Joe (1) has the manager 3, Alice (3) has 17, Bob (17) has 10, Jane (2) and Michael (8) have 16, Emma (16) has 10, and David (10) has no manager (NULL). On the left the hierarchy by Employee_key: 10 at the top with 17 and 16 under it, 3 under 17, 1 under 3, and 2 and 8 under 16](BI dimensional modeling_img/s05_1.png)

## 6. Variable-depth hierarchies: Bridge table

- Best practice - but adds complexity in terms of a new table
- The relation between *ParentEmployeeKey* and *ChildEmployeeKey* gives the hierarchical relation
- Hierarchical relationships within a dimension (e.g., manager and subordinate roles) can be modeled using a bridge table, which links different levels of the hierarchy.
- Example: In a retail store, sales transactions can be recorded at the cashier level, while still maintaining relationships to managers through the hierarchy. This can facilitate sales aggregation at manager levels.

![The dimension DimEmployee (EmployeeKey, SalesTerritoryKey, SalesPersonFlag, FirstName, LastName, Title, DepartmentName), the bridge table SalesHierarchyBridge (ParentEmployeeKey and ChildEmployeeKey, which together form its primary key, NumberOfLevels, TopLevelIndicator and BottomLevelIndicator) and the fact table FactResellerSales (SalesOrderNumber, SalesOrderLineNumber, EmployeeKey, ProductKey, OrderDateKey, OrderQuantity and SalesAmount). Colours mark the joins: the EmployeeKey of DimEmployee and ParentEmployeeKey in blue, ChildEmployeeKey and the EmployeeKey of the fact table in red](BI dimensional modeling_img/s06_2.jpg)

## 7. Variable-depth hierarchies: Bridge table

![A fact table (Fact_surrogate_ID, Products_ID, Employee_ID, Salesamount), a bridge table (Manager, Cashier, Number_levels, Bottom_indicator) and an employee dimension (Employee_ID, First_name, Last_name). The Employee_ID of the fact table is linked to Manager and Cashier of the bridge table, and both are linked to Employee_ID of the employee dimension](BI dimensional modeling_img/s07_3.png)

Hierarchy by Employee_ID

![The hierarchy by Employee_ID: 10 at the top, 17 and 16 under it, 3 under 17, 1 under 3, and 2 and 8 under 16](BI dimensional modeling_img/s07_4.png)

- Every employee also has a row with themselves as manager (*Number_levels* = 0), so a manager’s own sales are included

Example of Bridge table using Employee_ID

| Manager | Cashier | Number_levels | Bottom_indicator |
|---|---|---|---|
| 1 | 1 | 0 | 1 |
| 3 | 1 | 1 | 1 |
| 17 | 1 | 2 | 1 |
| 10 | 1 | 3 | 1 |
| 3 | 3 | 0 | 0 |
| 17 | 3 | 1 | 0 |
| 10 | 3 | 2 | 0 |
| 17 | 17 | 0 | 0 |
| 10 | 17 | 1 | 0 |
| 2 | 2 | 0 | 1 |
| 16 | 2 | 1 | 1 |
| 10 | 2 | 2 | 1 |
| 8 | 8 | 0 | 1 |
| 16 | 8 | 1 | 1 |
| 10 | 8 | 2 | 1 |
| 16 | 16 | 0 | 0 |
| 10 | 16 | 1 | 0 |
| 10 | 10 | 0 | 0 |

## 8. Outrigger tables

- Attributes related to each other are typically placed in one dimension
- Outriggers can be constructed due to e.g. different data sources or times of update
- Outriggers also eliminate redundant data and the amount of data that needs to be changed upon updates

![Sales_Fact (SalesPersonKey, other dimensions' foreign keys and the fact measures) points to Employee_Dimension (EmployeeKey, First Name, Last Name, Address, GeographyKey, HireDateKey, Marital Status, Total Children, OrganizationKey, Title, SalesPersonFlag and other attributes). Its three highlighted foreign keys GeographyKey, HireDateKey and OrganizationKey point to the outriggers Geography_Dimension, HireDate_Dimension and Organization_Dimension](BI dimensional modeling_img/s08_5.jpg)

## 9. Slowly changing dimensions

- Operational systems do not track changes to dimensional values (they are only concerned about being up-to-date)
- Management analysis wants to be able to track backwards in time
- Need to make ”as was” data compatible with the current context of analysis (”as is”)
- Based on the need to analyze both ”as is” and ”as was” one can utilize 8 different types of techniques (SCD type 0 - SCD type 7)
- Selection based on business analytic need. Considerations:
  - Apply SCD to all or only some dimensions?
  - Which attributes do we need to track changes for?
  - What data is relevant for the specific analytical processes?
- SCD type 0: Keep original (least likely)

## 10. SCD type 1: Overwrite existing data

- Overwrites historical values with most current values (thereby disregarding old values)

Initial Row

| Employee Key | First Name | Last Name | Title | HireDate | Marital Status | Base Rate | Row Created | Row Modified |
|---|---|---|---|---|---|---|---|---|
| 12345 | Guy | Gilbert | Prod Technician | 2007-08-01 | S | $12.45 | 2007-08-01 |  |

Current Row

| Employee Key | First Name | Last Name | Title | HireDate | Marital Status | Base Rate | Row Created | Row Modified |
|---|---|---|---|---|---|---|---|---|
| 12345 | Guy | Gilbert | Prod Supervisor | 2007-08-01 | S | $25.00 | 2007-08-01 | 2014-01-02 |

- Shortcomings: Cannot track back in time

## 11. SCD type 1 schema

- We can support our dimension by linking to the systems of record (SOR)

![The SCD type 1 table: Dimension_Durable_SK (PK) is the surrogate primary key, also referred to as durable supernatural key, which does not change values even though the natural key of the SOR changes its value. Dimension_NK (NK) is the natural key from one or more systems of record (SOR), and SOR_SK (FK) the attribute to identify the specific system of record. Other dimension attributes follow](BI dimensional modeling_img/s11_6.png)

- A SOR dimension enables us to identify the system of record

![The SOR dimension: SOR_SK (PK) is the key to identify each SOR, and SOR_Name, SOR_Module and SOR_Table are attributes to locate the precise location of the table in the SOR. Other SOR attributes follow](BI dimensional modeling_img/s11_7.png)

## 12. SCD type 2: Create new row

- Create a new row when an attribute changes
- Enables us to track records
- Whether we should perform ”as is” or ”as was” analysis is a business decision

| Durable_ID | ID | Last Name | Title | Hire Date | Marital Status | Base Rate | Effective Date | Ineffective Date | Current |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | Gilbert | Prod Technician | 2017-08-01 | S | $12.45 | 2017-08-01 | 2018-09-02 | 0 |
| 1 | 2 | Gilbert | Prod Technician | 2017-08-01 | M | $12.45 | 2018-09-02 | 2019-03-12 | 0 |
| 1 | 3 | Gilbert | Prod Technician | 2017-08-01 | M | $17.50 | 2019-03-12 | 2019-06-20 | 0 |
| 2 | 4 | Smith | Prod Technician | 2019-04-01 | S | $12.45 | 2019-04-01 | 9999-12-31 | 1 |
| 1 | 5 | Gilbert | Prod Supervisor | 2017-08-01 | M | $25.00 | 2019-06-20 | 9999-12-31 | 1 |

## 13. SCD type 2 schema I

![The SCD type 2 table: Dimension_Table_SK (PK) is the surrogate primary key, with a new row each time attributes are updated. Dimension_Durable_SK is the key to uniquely identify e.g. a customer or product, Dimension_NK (NK) the natural key from the SOR, and SOR_SK (FK) the key linking to a SOR dimension (if we have multiple SOR). Effective Date and Ineffective Date are the dates when the row became effective and ineffective, and Current Indicator is a Boolean indicating whether a row is the currently active row. Other dimension attributes follow](BI dimensional modeling_img/s13_8.png)

![Four rows of one member (Dimension Durable SK 12345, Dimension NK ABC123, SOR SK 2), with the table SKs 20123, 21357, 23488 and 24719. Their effective periods follow each other: 1/2/2007 to 2/3/2009, 2/4/2009 to 6/22/2012, 6/23/2012 to 1/1/2014, and 1/2/2014 to 12/31/9999. Only the last row has the current indicator Y](BI dimensional modeling_img/s13_9.jpg)

## 14. SCD type 2 schema II

- SCD type 2 also allows for including ”what will be” values (e.g. predicting future sales)
- The fact table’s foreign key is `Dimension1_ID`. It can also hold `Dimension1_Durable_ID`, but not as a foreign key: the durable key repeats in the type 2 dimension

![The fact table has the foreign keys Dimension1_ID and Other_dimensions_FK, the column Dimension1_Durable_ID without a key, and other attributes. Dimension1_ID points to the surrogate primary key Dimension1_ID of the type 2 dimension (Dimension1 - Type 2). The dimension also has the durable surrogate key Dimension1_Durable_ID, Effective_Date, Ineffective_Date, Current and other attributes](BI dimensional modeling_img/s14_10.png)

## 15. SCD type 2 - example

- `Dimension1` is a customer dimension: Ida Hansen moved from Aalborg to Aarhus in March 2025

Fact Table

| Dimension1_ID | Dimension1_Durable_ID | Date_ID | Sales_Amount |
|---|---|---|---|
| 1 | 1 | 20240905 | 250.00 |
| 2 | 2 | 20241120 | 99.00 |
| 3 | 1 | 20250410 | 280.00 |
| 2 | 2 | 20250612 | 75.00 |

Dimension1 - Type 2

| Dimension1_ID | Dimension1_Durable_ID | Effective_Date | Ineffective_Date | Current | Name | City |
|---|---|---|---|---|---|---|
| 1 | 1 | 2023-01-10 | 2025-03-01 | 0 | Ida Hansen | Aalborg |
| 2 | 2 | 2023-06-15 | 9999-12-31 | 1 | Oliver Lund | Odense |
| 3 | 1 | 2025-03-01 | 9999-12-31 | 1 | Ida Hansen | Aarhus |

- `Dimension1_ID` links each sale to the row that was valid on the day of the sale: Ida’s sale in September 2024 belongs to Aalborg (”as was”)
- `Dimension1_Durable_ID` is the same in all of Ida’s rows: with `Current = 1` it links all her sales to her current row, Aarhus (”as is”)

## 16. SCD type 3: Track changes using separate columns but overwrite the rest

- Has extra column(s) for the attribute(s) that are important to track
- Loss of intermediary information (only have original and current information)

![Initial row: Employee Key 12345, Guy Gilbert, title Prod Technician, original title Prod Technician, hire date 08/01/07, marital status S, base rate $12.45, effective date 08/01/07 and ineffective date 12/31/9999. Current row: the title is now Prod Supervisor, while the original title is still Prod Technician, the base rate is $25.00, and the effective date 01/02/14 indicates when the (new) title is effective from](BI dimensional modeling_img/s16_11.png)

## 17. SCD type 3 schema I

- Durable supernatural key: ”Durable” because values do not change even if SOR values change, and ”Supernatural” to distinguish it from the SOR natural key

![The SCD type 3 table: Dimension_Durable_SK (PK) is the surrogate key or durable supernatural key, Dimension_NK (NK) the SOR natural key, and SOR_SK (FK) the key linking to a SOR dimension (used if multiple SOR is used). Current_Value is the current value of the attribute using the SCD type 3 technique, and Original_Value or Previous_Value its original or previous value. Other dimension attributes follow](BI dimensional modeling_img/s17_12.png)

## 18. SCD type 3 schema II

- Only need a single foreign key from the fact table

![The fact table has the foreign key Dimension_Durable_SK, which points to the primary key Dimension_Durable_SK of the type 3 dimension, other dimensions' foreign keys and other attributes. The dimension also has Dimension_NK, SOR_SK, Current_Value, Original_Value or Previous_Value and other attributes](BI dimensional modeling_img/s18_13.jpg)

## 19. SCD type 4: Add mini-dimension

- Can be used when some attributes change slowly over time while other attributes change rapidly
- Having rapidly and slowly changing attributes in the same table can affect both loading data and BI query performance

![Sales Fact (CustomerKey, other dimensions' foreign keys and the fact measures) points to Customer Dimension (CustomerKey). Its attributes First Name, Last Name, Address, Birthdate, Gender and Total Children are slowly changing attributes, while Account Status, Account Loyalty Level, Credit Score A, Credit Score B and Income Level are more rapidly changing attributes (highlighted)](BI dimensional modeling_img/s19_14.jpg)

- A solution can be to add a mini-dimension (for the rapidly changing attributes)

## 20. SCD type 4: Single mini-dimension

- Split approach - single mini-dimension

![Sales Fact has the foreign keys CustomerKey and CustomerProfileKey. CustomerKey points to Customer Dimension with the slowly changing attributes (First Name, Last Name, Address, Birthdate, Gender, Total Children), and CustomerProfileKey to Customer Profile (Mini-) Dimension with the more rapidly changing attributes (Account Status, Account Loyalty Level, Credit Score A, Credit Score B, Income Level)](BI dimensional modeling_img/s20_15.jpg)

## 21. SCD type 4: Multiple mini-dimensions

- Make multiple mini-dimensions, where attributes are grouped based on different time/rate of updates

![Sales Fact has the foreign keys CustomerKey, CustomerProfile_01_Key and CustomerProfile_02_Key. CustomerKey points to Customer Dimension with the slowly changing attributes, CustomerProfile_01_Key to Customer Profile 1 Mini-Dimension (sub-group 1 of the rapidly changing attributes: Account Status, Account Loyalty Level, Income Level), and CustomerProfile_02_Key to Customer Profile 2 Mini-Dimension (sub-group 2: Credit Score A, Credit Score B)](BI dimensional modeling_img/s21_16.jpg)

## 22. SCD type 4: Band-valued mini-dimension

- Make rapidly changing mini-dimensions contain value ranges - this requires fewer updates
- Downside: A loss of information

![Sales Fact has the foreign keys CustomerKey and CustomerProfileKey. CustomerKey points to Customer Dimension with the slowly changing attributes, and CustomerProfileKey to Customer Value Banded Mini-Dimension, whose more rapidly changing attributes are bands: Age Band, Account Loyalty Bands, Credit Score Bands and Income Bands](BI dimensional modeling_img/s22_17.jpg)

## 23. SCD type 5: Mini-dimension and type 1 outrigger

- SCD type 5 combines types 4 and 1: the customer dimension also points to the customer’s current row in the mini-dimension (an outrigger), and this foreign key is overwritten (type 1) when the profile changes
- A direct connection between the mini-dimension and the dimension itself facilitates
  - Faster updating: Instead of adding a new row to the customer dimension when e.g. Account Status changes, we only update the CustomerProfileKey (FK) in the customer dimension
  - Less redundant information in join queries

![Sales Fact (CustomerKey, CustomerProfileKey, other dimensions' foreign keys and the fact measures) points to both Customer Dimension and Customer Profile Mini-Dimension (CustomerProfileKey, Account Status, Account Loyalty Level, Credit Score A, Credit Score B, Income Level). Customer Dimension also has CustomerProfileKey as a foreign key, with a dotted line to the mini-dimension](BI dimensional modeling_img/s23_18.jpg)

## 24. SCD type 5 - example

Sales Fact

| CustomerKey | CustomerProfileKey | DateKey | SalesAmount |
|---|---|---|---|
| 1 | 2 | 20250310 | 400.00 |
| 2 | 1 | 20250402 | 120.00 |
| 1 | 3 | 20251105 | 650.00 |

Customer Dimension

| CustomerKey | CustomerProfileKey | First Name | Last Name |
|---|---|---|---|
| 1 | 3 | Ida | Hansen |
| 2 | 1 | Oliver | Lund |

Customer Profile Mini-Dimension

| CustomerProfileKey | Account Status | Account Loyalty Level |
|---|---|---|
| 1 | Active | Bronze |
| 2 | Active | Silver |
| 3 | Active | Gold |

- Ida moved up from Silver to Gold in October 2025: each sale keeps the profile Ida had on the day of the sale (2 before, 3 after), as in type 4
- The `CustomerProfileKey` in the customer dimension was overwritten from 2 to 3 (type 1), so it always points to Ida’s current profile

## 25. SCD type 6

- SCD type 6 combines type 1 (overwrite data), type 2 (add rows upon updates), and type 3 (add columns for the attribute that we wish to track). We will not go deeper into this type.

## 26. SCD type 7: Use both type 1 and type 2

- Create a type 1 version of the dimension (only current values) together with a type 2 version of the dimension (create new rows)
- Enables tracking of historical data (type 2) and fast query and easy overview (type 1)
- Easy access to ”as is” analysis but still a possibility to track data over time

![Current table: Dimension1 - Type 1, with Dimension1_Durable_ID (PK, surrogate) and other attributes. Fact table: Dimension1_ID, Dimension1_Durable_ID and Other_dimensions_FK (all foreign keys) and other attributes. History table: Dimension1 - Type 2, with Dimension1_ID (PK, surrogate), Dimension1_Durable_ID (surrogate), Effective_Date, Ineffective_Date, Current and other attributes. The Dimension1_Durable_ID of the fact table is linked to the current table, and its Dimension1_ID to the history table](BI dimensional modeling_img/s26_19.png)

## 27. SCD type 7 - example

Dimension1 - Type 1 (current table)

| Dimension1_Durable_ID | Name | City |
|---|---|---|
| 1 | Ida Hansen | Aarhus |
| 2 | Oliver Lund | Odense |

Fact Table

| Dimension1_ID | Dimension1_Durable_ID | Date_ID | Sales_Amount |
|---|---|---|---|
| 1 | 1 | 20240905 | 250.00 |
| 2 | 2 | 20241120 | 99.00 |
| 3 | 1 | 20250410 | 280.00 |
| 2 | 2 | 20250612 | 75.00 |

Dimension1 - Type 2 (history table)

| Dimension1_ID | Dimension1_Durable_ID | Effective_Date | Ineffective_Date | Current | Name | City |
|---|---|---|---|---|---|---|
| 1 | 1 | 2023-01-10 | 2025-03-01 | 0 | Ida Hansen | Aalborg |
| 2 | 2 | 2023-06-15 | 9999-12-31 | 1 | Oliver Lund | Odense |
| 3 | 1 | 2025-03-01 | 9999-12-31 | 1 | Ida Hansen | Aarhus |

- ”As is”: link `Dimension1_Durable_ID` to the current table: all of Ida’s sales (530.00) belong to Aarhus
- ”As was”: link `Dimension1_ID` to the history table: Ida’s sales are 250.00 in Aalborg and 280.00 in Aarhus

## 28. Causal and multivalued dimensions

- Causal dimension: It is often important to store information about why e.g. a sale occurred (consider if such a dimension can be useful)
- Multivalued dimensions: Many-to-many relations (e.g. one patient can have many diagnoses and one diagnosis can be associated with many patients)
  - Pick one value: e.g. only pick one diagnosis for a patient (downside: loss of information)
  - Extend the attributes: Have e.g. 10 attributes that can store patient diagnoses (downside: repeating groups, upper limit on the number of diagnoses and hard to find the total number of different diagnoses)
  - Bridge table: Accommodate the many-to-many relationship

## 29. Multivalued dimensions - bridge table

- Note: The bridge table holds a composite primary key, consisting of the columns ”Group_key” and ”Diagnosis_key”.

![A fact table (Group_key, Patient_key, Provider_key), a bridge table (Group_key, Diagnosis_key) and a diagnosis dimension (Diagnosis_key, ICD-9 code, Diagnosis_type, Diagnosis_description). The Group_key of the fact table is linked to Group_key of the bridge table, and the Diagnosis_key of the bridge table to the dimension. In the example rows, patients 1 and 3 have the group 10, patients 2 and 4 the group 2 and patient 5 the group 15. Group 10 holds the diagnoses 4 and 1, group 2 the diagnosis 2 and group 15 the diagnoses 4 and 5. The diagnoses are 1 Diabetes mellitus, 2 Essential hypertension, 3 Gastroesophageal reflux (acute), 4 Asthma, unspecified type, and 5 Osteoarthritis](BI dimensional modeling_img/s29_20.png)

## 30. Junk dimensions

- Used to handle many different low-cardinality system codes, identifiers etc.
- I.e. many different types of codes that each do not have many distinct values. Instead of putting them into their own small separate dimensions, they are combined in one junk dimension

![A junk dimension with the columns Junk_ID, Group_Name, Code, Code_Description, SOR_Table_Name and SOR_Field_Name. Rows 201 to 208 are promotion status codes (e.g. A Approved, C Cancelled, X Expired) from the status field of imm_promo_header, rows 401 to 407 order status codes (e.g. E Estimated, H On Hold, P Pending) from order_status_code of imm_item_order_wkbk, and rows 501 to 504 price type codes (C Cost Base, F Freight Pass Thru, N Net Price, R Retail) from price_type_code of bn_item](BI dimensional modeling_img/s30_21.png)

## 31. Other types of dimensions

- Value band reporting: Create a table with value bands
- Alternate dimensions: how to handle that different business functions have different definitions/usages of dimensions
  - Hot swappable dimension: Create alternative dimensions for each business function or process (e.g. 3 alternate product dimensions)
  - Custom dimension groups: Create an outrigger from the dimension that identifies each grouping. The outrigger will have a column for each group. A foreign key in the dimension can then link the product to the outrigger, and the various groupings can be identified from the outrigger columns.
