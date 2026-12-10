-- Suggested solutions to the exercises of SQL in practice IV, "Update, delete, triggers, like and indexes"
-- Exercises 1-4 and 10: one of your own databases, after the statements of "The tables for today"
-- Exercises 5-9: the dvdrental database (the schema bi_five)
-- Exercise 11: one of your own databases (the schema bi_trigger)

-- Exercise 1
update bi_four.department    
set department_name = 'Computer and Data Science'
where department_code = 1; 
-- Exercise 2
update bi_four.student  
set department_code = (select d.department_code from bi_four.department d
				       where d.department_name  = 'Computer and Data Science')
where  
student_name  = 'Pia'; 

-- Exercise 3
delete 
from bi_four.student_course sc   
where  
sc.student_number  = 
		(select s.student_number 
		from bi_four.student s 
		where s.student_name = 'Pia');  

delete
from bi_four.student s
where s.student_name = 'Pia';

--- Exercise 4
create table bi_four.course_hist(
	course_hist_sk serial primary key,
	course_code_durable integer, 
	course_name varchar(250),
	course_major varchar(250),
	effective_date timestamp,
	ineffective_date timestamp,
	current_indicator boolean,
	constraint fk_course_hist foreign key (course_code_durable)
	references bi_four.course (course_id));

insert into bi_four.course_hist 
	VALUES (default, 1, 'Programming I', 'BSc in Computer Science', current_timestamp(0), '3022-10-30 23:19:23', '1')
		  ,(default, 2, 'Principles of Economics', 'BSc in Economics', current_timestamp(0), '3022-10-30 23:19:23', '1')
		  ,(default, 3, 'Distributed systems', 'BSc in Computer Science', current_timestamp(0), '3022-10-30 23:19:23', '1')
		  ,(default, 4, 'Animal Law', 'BSc in Law', current_timestamp(0), '3022-10-30 23:19:23', '1')
		  ,(default, 5, 'Biochemistry', 'BSc in Medicine', current_timestamp(0), '3022-10-30 23:19:23', '1');
		 
--- Create function to be used in trigger
create or replace function log_course_changes()  
  returns trigger   
  language PLPGSQL  
  as  
$$  
begin  
    if new.course_name <> old.course_name then  
    	 --- Update ineffective date and current indicator on old row
         update bi_four.course_hist    
		 set ineffective_date = now(),
		 	 current_indicator = '0'
         where course_hist_sk = (select max(course_hist_sk) 
		                             from bi_four.course_hist  ch 
                                	 where (ch.course_code_durable = old.course_id));
    	 --- Insert new values in new row
    	 insert into bi_four.course_hist(course_hist_sk, course_code_durable,
         							 course_name, course_major, 
         							 effective_date, ineffective_date, current_indicator)  
         values(default, old.course_id, new.course_name, 
                old.course_major, now(), '3022-10-30 23:19:23', '1');           
    end if;  
return new;  
end;  
$$;

--- Create trigger
create or replace trigger log_course_changes
 before update  
 on bi_four.course  
 for each row  
 execute procedure log_course_changes();  
		 

update bi_four.course    
set course_name= 'Programming 1.01'
where course_id = 1;
		 
--- Exercise 5
select *  
from bi_five.training t  
where t.text like '%Henry%'; 

--- Exercise 6
select *  
from bi_five.training t  
where t.text like '%p_';

--- Exercise 7
explain analyze select *  
from bi_five.turkers t
order by t.phone;

explain analyze select *  
from bi_five.turkers_indexes ti
order by ti.phone;

--- Exercise 8
explain analyze select *  
from bi_five.training t  
order by t.line, t.chapter;

explain analyze select *  
from bi_five.training_indexes ti
order by ti.line, ti.chapter;
/*The line and chapter columns together hold the index*/

--- Exercise 9
explain analyze select *
from bi_five.training t
left join bi_five.turkers ts 
on t.turk_fk = ts.turk_pk
order by ts.phone;

explain analyze select *
from bi_five.training_indexes ti 
left join bi_five.turkers_indexes ti2 
on ti.turk_fk = ti2.turk_pk
order by ti2.phone;
/*After the join operation the index on the phone column is no longer used.
We cannot say that one query is in general faster than another */

--- Exercise 10
create table bi_four.Department_index (
	department_code serial primary key,
	department_name varchar(255),
	department_location varchar(255),
	last_update timestamp(0) without time zone default current_timestamp(0)
);

insert into bi_four.Department_index
	values (default, 'Computer Science', 'Aarhus C')
		  ,(default, 'Economics and Business Economics', 'Aarhus V')
		  ,(default, 'Law', 'Aarhus C')
		  ,(default, 'Medicine', 'Aarhus C');
		 
create index idx_department_name   
ON bi_four.department_index(department_name);

--- Exercise 11 - SCD type 7
drop schema if exists bi_trigger cascade;

create schema bi_trigger;

--- Create customer_history table
create table bi_trigger.customer_history (
	customer_sk serial primary key,
	customer_durable_sk integer, 
	effective_date date,
	ineffective_date date,
	current_indicator boolean,
	firstname varchar(50),
	location_postcode varchar(20)
);

-- A row ends on the day the next row of the same customer starts, and the current rows end 9999-12-31
insert into bi_trigger.customer_history
values (default, 1, '2023-02-01', '2023-11-09', '0', 'Donald', 98052),
       (default, 2, '2023-10-10', '9999-12-31', '1', 'Victoria', 46908),
       (default, 1, '2023-11-09', '9999-12-31', '1', 'Donald', 67133);


      
--- Create dimproduct table
create table bi_trigger.products (
	product_sk serial primary key,
	name text,
	color varchar(50)
);

insert into bi_trigger.products 
values (default, 'HL Road Frame - Black, 58', 'Black'),
       (default, 'AWC Logo Cap', 'Multi'),
       (default, 'Long-Sleeve Logo Jersey, L', 'Multi'),
       (default, 'Road-150, 52', 'Red');

---- Create customer_current table
create table bi_trigger.customer_current (
	customer_durable_sk serial primary key,
	firstname varchar(50),
	location_postcode varchar(50),
	last_update date default current_date
);

insert into bi_trigger.customer_current
values (default, 'Donald', 67133, '2023-11-09'),
       (default, 'Victoria', 46908, '2023-10-10');

---- Create fact table
create table bi_trigger.fact_sale (
	customer_sk integer,
	customer_durable_sk integer,
	product_sk integer,
	date_sk integer,
	sales_quantity integer,
	unit_price decimal(10,3),
	constraint primary_key_fact primary key (customer_sk, customer_durable_sk, product_sk, date_sk),
	constraint customer_sk_fk foreign key (customer_sk) references bi_trigger.customer_history(customer_sk),
	constraint customer_durable_sk_fk2 foreign key (customer_durable_sk) references bi_trigger.customer_current(customer_durable_sk),
	constraint products_sk_fk foreign key (product_sk) references bi_trigger.products(product_sk)
);

-- date_sk is the date as YYYYMMDD, and the sale of 15 September 2023 belongs to Donald's row of that time
-- (customer_sk 1): the 2023 version had 20231810 and 20231509 (YYYYDDMM), and customer_sk 3 for that sale
insert into bi_trigger.fact_sale 
values (1, 1, 2, 20230202, 1, 349),
       (2, 2, 3, 20231018, 1, 20),
       (1, 1, 4, 20230915, 1, 503);

--- Creating trigger function for location_postcode
create or replace function postcode_change()  
  returns trigger   
  language PLPGSQL  
  as  
$$  
begin  
    if new.location_postcode <> old.location_postcode then  
    	 --- Update ineffective date and current indicator on old row
         update bi_trigger.customer_history    
		 set ineffective_date = current_date,
		 	 current_indicator = '0'
         where customer_sk = (select max(customer_sk) 
		                             from bi_trigger.customer_history  ch 
                                	 where (ch.customer_durable_sk = old.customer_durable_sk));
    	 --- Insert new values in new row
    	 insert into bi_trigger.customer_history(customer_sk, customer_durable_sk,
         							 effective_date, ineffective_date, 
         							 current_indicator, firstname, location_postcode)  
         values(default, old.customer_durable_sk, current_date, '9999-12-31', '1',
                old.firstname, new.location_postcode);           
    end if;  
return new;  
end;  
$$;
      
--- Create the trigger
create or replace trigger location_postcode_change
before update
on bi_trigger.customer_current
for each row 
execute procedure postcode_change();

--- Make updates to customer_current of Donald
update bi_trigger.customer_current
set location_postcode = 32584,
    last_update = default
where customer_durable_sk = 1;    

--- Make updates to customer_current of Victoria
update bi_trigger.customer_current
set location_postcode = 73611,
    last_update = default
where customer_durable_sk = 2;
