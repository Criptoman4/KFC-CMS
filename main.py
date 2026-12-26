employees_db=[]

while True:

    print("KFC CORPORATE MANAGEMENT")
    print(
        "1.Human Resource\n"
        "2.Product Management\n"
        "3.Sales Management\n"
        "4.Finance\n"
        "5.Exit"
    )
    ##predefined stuffs..

    choice=int(input("Enter department:"))

#HR-ch1

    if choice==1:
        while True:
            print(
                "1.View employees\n"
                "2.Add employee\n"
                "3.Remove Employee\n"
                "4.Search employeE\n"
                "5. back"
            )

            hr_choice=int(input("Enter choice:"))

            if hr_choice==5:
                break

            #view empls
            elif hr_choice==1:
                for emp in employees_db:
                    print("Emp_ID","Emp_name","Emp_sal")
                    print(emp[0],emp[1],emp[2])

            #employee add
            elif hr_choice==2:
                num=int(input("Enter no of employees:"))
                for i in range(num):
                    c=[]
                    emp_id=input("Employee ID: ").upper()
                    emp_nm=input("Employee Name: ").title()
                    emp_sal=int(input("Employee Salary"))
                    c=[emp_id, emp_nm,emp_sal]
                    employees_db.append(c)

            elif hr_choice==3:
                emp_id = input("Employee ID: ").upper()

                for i in range(len(employees_db)):
                    if employees_db[i][0] == emp_id:
                        print("Removing employee:", employees_db[i][1])
                        employees_db.pop(i)
                        break

            elif hr_choice==4:
                for i in range(len(employees_db)):
                    if employees_db[i][0]==input("Employee ID: ").upper():
                        print("Employee found")
                        print(employees_db[i])
            else:print("Invalid Argument.")

#Product Mgmt-ch2

    if choice==2:
       pass
    if choice==3:
       pass #Sales
    if choice==4:
       pass #finance
    if choice==5:break