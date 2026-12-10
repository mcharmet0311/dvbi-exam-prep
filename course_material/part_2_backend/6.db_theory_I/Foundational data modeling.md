# Foundational data modeling

_Source: Foundational data modeling.html — 27 slides_

## 1. Foundational data modeling

## 2. Overview

1. Data Model(ing)
2. ER modeling overview
3. Data normalization

## 3. Entity-Relationship (ER) models

- Used in operational systems
  - Operational system handles transactional processes such as shipment of goods, customer orders, and IT bug reports
  - Expect to consider normalized data
- Dimensional modeling
  - Cornerstone for BI applications
- Most operational databases feeding into BI environment use normalized data
- ER provides the foundation for many dimensional modeling concepts

## 4. Data models and data modeling

- Data models: Data structure and business requirements
  - Based on business requirements
  - Is a template for building the database architecture
  - Three types: conceptual, logical, and physical
- Data modeling: Structured approach to
  - Build the data models
  - Gather business requirement
  - Support application specifications, development, and deployment
  - Data modeling tools can aid with visual representation of data model

## 5. Three levels of data models

![Three levels of data models: the conceptual data model (business view) at the top, the logical data model (architect view) with transaction or operations applications and BI or analytical applications in the middle, and the physical data model (developer view) with operational systems, operational data store, data warehouse, and data marts or cubes at the bottom](Foundational data modeling_img/s05_1.png)

Three levels of data models

## 6. Three levels of data models

- Conceptual data model
  - High level
  - Effective for communication with business
- Logical data model
  - Focus for design of BI application
  - Understand details but not actual implementation
  - Form relationships between data objects and entities
- Physical data model
  - Details how data will be implemented
  - Developers will convert logical data model to actual tables, columns, keys, etc.
  - Requires in-depth knowledge of specific DBMS

## 7. Data modeling workflow

![Data modeling workflow: gather business requirements, develop conceptual data model, create logical data model, design physical data model, database. Below the steps: business requirements, data requirements, create application specifications, develop applications, deploy applications](Foundational data modeling_img/s07_2.png)

Data modeling workflow

## 8. ER building blocks

- Entity
  - Person, place, thing, event, etc.
- Relationships
  - How entities are related to one another
  - Represent business rule or constraint
  - E.g. Person (entity) owns an email address (entity)
- Attributes
  - Distinct characteristic of an entity
  - E.g. a person (entity) can have attributes such as name, birthday, and address

## 9. ER building blocks

![ER building blocks: the entity Person with its attributes (BusinessEntityID, PersonType, NameStyle, Title, FirstName and more) and the entity EmailAddress, connected by the relationship Person has E-mail(s), E-mail owned by person](Foundational data modeling_img/s09_3.png)

## 10. Types of entities and attributes

- Entities
  - Independent entities: Do not need other entities to exist
  - Dependent entities: Child records that need a parent to exist
- Attributes
  - Key (uniquely identify an attribute)
  - Non-key (does not uniquely identify an attribute)

![Two types of entities: SalesOrderHeader is independent, SalesOrderDetail is dependent on it. Two types of attributes: in SalesTerritory, TerritoryID is the key and Name, Group, SalesYTD, SalesLastYear, CostYTD and CostLastYear are non-key attributes](Foundational data modeling_img/s10_4.png)

## 11. Keys

- Candidate key: Attribute or *group of attributes* that uniquely identifies each instance of an entity
  - There may be more than one attribute that can uniquely identify an instance
  - Composite key: A candidate key that consists of two or more attributes that together uniquely identify an instance
- Candidate keys can be further broken into
  - Primary key (PK): If there are several candidate keys, we need to designate a primary key
  - Alternate key (AK): A candidate key not selected as the primary key
- Foreign key (FK): An attribute in a child that exists as a primary key in the parent
  - Prevents invalid data to be inserted in the child table (the data must also exist in the parent table primary key)
  - *Facilitates joining tables*

![Foreign key: the column CustomerID (FK) in the child table SalesOrderHeader holds the values 1, 1 and 2, and each value points to the row with the same value in the primary key CustomerID (PK) of the parent table Customer (1 Anna, 2 Ben, 3 Clara). A new row with CustomerID 7 is rejected, as customer 7 does not exist](Foundational data modeling_img/s11_5.svg)

## 12. Keys - example

![Keys in the entity SalesOrderHeader: SalesOrderID is the primary key, SalesOrderNumber an alternate key, and CustomerID, SalesPersonID, TerritoryID, BillToAddressID, ShipMethodID and CreditCardID are foreign keys. Primary and alternate keys are candidate keys](Foundational data modeling_img/s12_6.jpg)

## 13. Relationship cardinality

- Cardinality: How many occurrences that can take place between the entities (think of entities as tables in DBeaver)
- One-to-one: One instance in an entity corresponds to only one instance in another entity (e.g. one employee has one employee ID)
- One-to-many: One instance in an entity can correspond to many instances in another entity (e.g. one customer can have many sales orders)
- Many-to-one: Many instances in an entity correspond to only one instance in another entity (e.g. many survey responses can relate to the same question)
- Many-to-many: Many instances in one entity can correspond to many instances in another entity (e.g. many diagnoses and many procedures for treatment)

![The four cardinality types with the examples of the text. One-to-one: each employee (Eva, Jon, Mia) has one employee ID (E01, E02, E03). One-to-many: the customer Anna has the sales orders 1001 and 1002, and Ben has 1003. Many-to-one: the survey responses R1 and R2 relate to question Q1, and R3 to question Q2. Many-to-many: the diagnosis Fracture is treated with Cast and X-ray, and Sprain with X-ray and Bandage](Foundational data modeling_img/s13_7.svg)

## 14. Many-to-many relationships

![The many-to-many relationship between actor and film in dvdrental: the bridge table film_actor holds actor_id and film_id](Foundational data modeling_img/s14_8.png)

Many-to-many relationship (from dvdrental database)

- Most difficult to implement, and often handled with a ”bridge” table
- One actor can be in many films, and one film can have many actors

## 15. Types of relationship models I

- Identifying relationship
  - The parent entity’s primary key helps identify rows in the child entity (i.e., the primary key of the parent entity must be a part of the primary key of the child entity).
- Nonidentifying Mandatory relationship
  - The parent entity primary key *must* occur in the child entity but it does not identify it uniquely
- Nonidentifying optional relationship
  - The parent entity primary key *can optionally* occur in the child entity and it does not identify it uniquely

## 16. Identifying relationships

![The child entity film_category has the composite primary key film_id and category_id; category_id is the primary key of the parent entity category](Foundational data modeling_img/s16_9.png)

Identifying relationship (from dvdrental database)

- ”category_id” in the ”category” table can exist independently
- ”category_id” in the ”film_category” table helps identify rows in the ”film_category” table.

## 17. Non-identifying relationships

![The child entity city has the primary key city_id and the non-key country_id, which is the primary key of the parent entity country](Foundational data modeling_img/s17_10.png)

Non-identifying relationships (from dvdrental database)

- Non-identifying mandatory relationship: ”country_id” cannot be NULL
- Non-identifying optional relationship: ”country_id” can be NULL

## 18. Types of relationship models II

- Recursive relationships
  - A non-identifying, non-mandatory relationship where an entity is both parent and child
  - An employee has a manager who is also an employee (with a possible manager). Hence, a given manager will be recorded in both the *EmployeeKey* column and also in the *ManagerKey* column (with the same ID number)

![The entity DimEmployee with the primary key EmployeeKey and the foreign key ManagerKey; a dashed line goes from ManagerKey back to EmployeeKey in the same entity](Foundational data modeling_img/s18_11.svg)

## 19. Referential integrity (RI)

- RI ensures that relations between tables are consistent
- When inserting, updating or deleting instances the RI rules cannot be violated
- RI rules include
  - Cardinality rules (e.g. one-to-many, one-to-one, etc)
  - Type of relationship models (e.g. identifying, nonidentifying optional, etc.)
- Two ways to enforce RI
  - Use database functionality such as foreign keys
  - Develop ETL code that ensures the data inserted, updated, or deleted obeys the RI rules (best practice for BI applications)

## 20. Normalization

- Normalization is an ER approach to reduce data redundancy and maintain transactional integrity
- Downside of normalization (especially with complex models): Can be hard to understand, may reduce performance, and can take time to design and code
- There are 5 normalization levels, but we will only treat the first three
- In operational systems, the goal is very often to reach *third normal form*
- Third normal form enables transactional integrity while balancing complexity and performance
- In BI (with a dimensional model), it is not a goal to reach a normal form
- Still, we need to understand the principle as you are very likely to encounter normalized databases when extracting information

## 21. First normal form

- Has no repeating groups of attributes within entities
- Normalizing to first normal form: For each attribute ask the question ”does this attribute occur more than once?”
- If no, then you have no repeating groups
- If yes:
  - Build and name a new entity
  - Move repeating groups to new entity
  - Set primary key on new entity
  - Build an identifying relationship between the original entity and the newly created entity

## 22. First normal form example

![The student flat file becomes the entity Student with Student number as the primary key](Foundational data modeling_img/s22_12.jpg) ![Violation: the entity Student holds the repeating groups Course id, Course name and Course major 1 and 2. Solution, with no repeating groups: Student without the courses, and a new entity Student Course with Student number (FK) and Course id, Course name and Course major, where a student takes courses](Foundational data modeling_img/s22_13.png)

Student number and course id together form the primary key (a composite primary key) in the Student Course entity

## 23. Second normal form

- Partial-key dependency: A non-key attribute is dependent on a part of a primary key
- If we have any non-key attributes that are (partial) dependent on the primary key then
  - Build and name a new entity
  - Move all attributes with the same (partial) dependence to a new entity
  - Determine primary key of new entity
  - Build relationship from new entity pointing back to the original entity that had the (partial) dependency

## 24. Second normal form example

![Violation: Course name and Course major in Student Course depend on Course id alone. Solution: a new entity Course with Course id, Course name and Course major, which defines Student Course](Foundational data modeling_img/s24_14.png)

”Course id” is a part of the composite primary key. Both ”Course name” and ”Course major” depend on ”Course id”, and therefore partially depend on the primary key, which results in a violation of second normal form

## 25. Third normal form

- Purpose is to have attributes that are related to one another get split out in their own entity
- If a non-key attribute depends on some other non-key attribute then
  - Create new entity containing all attributes with the same non-key dependency
  - Use the dependent attributes as primary key in the new entity
  - Build a non-mandatory relationship from new entity back to original entity

## 26. Third normal form example

![Violation: Department name, Department location and Department code in Student depend on each other. Solution: a new entity Department with Department code, Department name and Department location, to which each Student belongs](Foundational data modeling_img/s26_15.png)

As ”Department name”, ”Department location”, and ”Department code” depend on each other, they are split into their own entity

## 27. Summary normalization

- First normal form: No repeating groups of attributes within the entity
- Second normal form: No partial dependence between primary key and non-key attribute
- Third normal form: No non-key attributes depend on other non-key attributes
- When moving from first normal form to second or third normal form, we create new entities
