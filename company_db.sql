create database company_db;

use company_db;

create table employees(employee_id int Primary Key,
				       name varchar(100) not null,
                       age int,
                       department varchar(50),
                       salary decimal(10,2));