import mysql.connector

class Employee:

    def __init__(self):
        try:
            self.connection=mysql.connector.connect(user="root",password="root",host="localhost",database="company_db")
            self.cursor=self.connection.cursor()
            print(self.connection)
            print("CONNECTED SUCCESSFULLY")
        except:
            print("FAILED TO CONNECT")

    def insert_employee(self):

        try:
            employee_id=int(input("Enter Employee ID:"))
            name=input("Enter Name :")
            age=int(input("Enter Age :"))
            department=input("Enter Department :")
            salary=float(input("Enter Salary :"))

            query="insert into employees(employee_id,name,age,department,salary)values(%s,%s,%s,%s,%s)"
            data=(employee_id,name,age,department,salary)
            self.cursor.execute(query,data)
            self.connection.commit()
            print("EMPLOYEE INSERTED SUCCESSFULLY")
        except:
            print("FAILED TO INSERT EMPLOYEE")


    def display_employee(self):

        try:
            query="select * from employees"
            self.cursor.execute(query)
            record=self.cursor.fetchall()
            if record:
                for i in record:
                    print(i)
            else:
                print("NO RECORD FOUND")

        except:
            print("FAILED TO DISPLAY EMPLOYEE")


    def search_employee(self):

        try:
            emp_id=int(input("Enter Employee ID :"))
            query="select * from employees where employee_id=%s"
            data=(emp_id,)
            self.cursor.execute(query,data)
            record=self.cursor.fetchone()
            if record:
                print(record)
            else:
                print("RECORD NOT FOUND")
        except:
            print("FAILED TO SEARCH EMPLOYEE")


    def update_employee(self):

        try:
            emp_id=int(input("Enter Employee ID :"))
            new_salary=float(input("Enter New Salary :"))
            query="update employees set salary=%s where employee_id=%s"
            data=(new_salary,emp_id)
            self.cursor.execute(query,data)
            self.connection.commit()

            if self.cursor.rowcount>0:
                print("UPDATED SUCCESSFULLY")
            else:
                print("NO RECORD FOUND")
        except:
            print("FAILED TO UPDATE EMPLOYEE")

    def delete_employee(self):
        try:
            emp_id=int(input("Enter Employee ID to delete :"))
            query="delete from employees where employee_id=%s"
            data=(emp_id,)
            self.cursor.execute(query,data)
            self.connection.commit()
            if self.cursor.rowcount>0:
                print("EMPLOYEE RECORD DELETED")
            else:
                print("RECORD NOT FOUND")
        except:
            print("FAILED TO DELETE EMPLOYEE")

    def highest_salary_employee(self):

        try:
            query="select * from employees where salary>50000"
            self.cursor.execute(query)
            record=self.cursor.fetchall()

            if record:
                for i in record:
                    print(i)
            else:
                print("NO EMPLOYEES FOUND WITH SALARY GREATER THAN 50000")

        except:
            print("FAILED TO GET EMPLOYEE WITH HIGHEST SALARY")


    def department_count(self):

        try:
            query="select department,count(*) from employees group by department"
            self.cursor.execute(query)
            record=self.cursor.fetchall()
            if record:
                for i in record:
                    print("Department=",i[0],"Count=",i[1])
            else:
                print("NO RECORD FOUND")

        except:
            print("FAILED TO GET DEPARTMENT COUNT")

    def second_highest_salary(self):
        try:
            query="select * from employees where salary=(select distinct salary from employees order by salary desc limit 1 offset 1)"
            self.cursor.execute(query)
            record = self.cursor.fetchall()
            if record:
                for i in record:
                    print(i)
            else:
                print("RECORD NOT FOUND")

        except:
            print("FAILED TO GET SECOND HIGHEST SALARY")



e=Employee()

while(True):
    print("1. Insert Employee\n2. Display All Employee\n3. Search Employee\n4. Update Employee\n5. Delete Employee\n6. Highest Salary Employee\n7. Department Count\n8. Second Highest Salary\n9. Exit")
    ch=int(input("Enter your choice(1-7):"))

    if ch==1:
        e.insert_employee()

    elif ch==2:
        e.display_employee()

    elif ch==3:
        e.search_employee()

    elif ch==4:
        e.update_employee()

    elif ch==5:
        e.delete_employee()

    elif ch==6:
        e.highest_salary_employee()

    elif ch==7:
        e.department_count()

    elif ch==8:
        e.second_highest_salary()

    elif ch==9:
        exit()

    else:
        print("Invalid Choice")

