employees_db=[]
products_db=[
    ["P01","Chicken Zinger Burger",199,30],
    ["P02","Classic Chicken Burger",149,25],
    ["P03","Double Down Burger",249,15],
    ["P04","Hot and Crispy Chicken",129,40],
    ["P05","Chicken Bucket 8pc",699,20],
    ["P06","Chicken Popcorn",179,35],
    ["P07","Chicken Strips 3pc",149,30],
    ["P08","French Fries",99,50],
    ["P09","Chicken Roll",139,25],
    ["P10","Rice Bowl",199,20],
    ["P11","Pepsi",59,60],
    ["P12","7UP",59,60],
    ["P13","Chocolate Brownie",89,20],
    ["P14","Veg Zinger Burger",159,15],
    ["P15","Zinger Meal Combo",299,20]
]
sales_db=[]
expenses_db=[]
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
        while True:
            print(
                "1. View Producrs\n"
                "2. Add Products\n"
                "3.Remove Product\n"
                "4.Update stock\n"
                "5.Back"
            )
            pm_choice=int(input("Enter choice: "))
            if pm_choice==1:
                for prod in products_db:
                    print("product ID","product name","price","stock")
                    print(prod[0],prod[1],prod[2],prod[3])
            elif pm_choice==2:
                c=[]
                prod_id=input("Product ID:").upper()
                prod_nm=input("Product Name:").title()
                prod_price=int(input("Product Price:"))
                prod_stock=int(input("Product Stock:"))
                c=[prod_id,prod_nm,prod_price,prod_stock]
                products_db.append(c)

            elif pm_choice==3:
                prod_id=input("Product ID:").upper()
                for i in range(len(products_db)):
                    if products_db[i][0]==prod_id:
                        print("Removing product")
                        products_db.pop(1)
            

            elif pm_choice==4:
                prod_id=input("Product ID:").upper()
                for prod in products_db:
                    if prod[0]==prod_id:
                        prod[3]=int(input("Enter new stock:"))
                        print("Stock Updated")
                        
            elif pm_choice==5:
                break

            else:print("Invalid choice")



    
    
    #SALESSSSSS my fav..not relly...but still

    if choice==3:
        while True:
            print(
                "1. Create order\n"
                "2. View sales history\n"
                "3. Back"
            )

            sl_choice=int(input("Enter choice: "))

            if sl_choice==1:
                for prod in products_db:
                    print(prod[0],prod[1],prod[2],prod[3])

                prod_id=input("Enter Product ID:").upper()
                for prod in products_db:
                    if prod[0]==prod_id:
                        quantity=int(input("Enter quantity:"))
                        if quantity>prod[3] or quantity<=0:
                            print("Invalid quantity or insufficient stock")
                        else:
                            total=quantity*prod[2]
                            prod[3]=prod[3]-quantity
                            sale_id=len(sales_db)+1
                            c=[sale_id,prod_id,quantity,total]
                            sales_db.append(c)

                            print("----- KFC BILL -----")
                            print("Sale ID:",sale_id)
                            print("Product:",prod[1])
                            print("Quantity:",quantity)
                            print("Total: Rs.",total)
                            print("--------------------")
                        break
                else:
                    print("Product not found")

            elif sl_choice==2:
                print("Sale ID","Product ID","Quantity","Total")
                for sale in sales_db:
                    print(sale[0],sale[1],sale[2],sale[3])

            elif sl_choice==3:
                break

            else:
                print("Invalid choice")

    #FINANCE-ch4

    if choice==4:
        while True:
            print(
                "1.Financial report\n"
                "2.Add expense\n"
                "3.View expenses\n"
                "4.Sales statistics\n"
                "5.Back"
            )

            fn_choice=int(input("Enter choice:"))

            if fn_choice==1:
                revenue=[]
                salaries=[]
                expenses=[]

                for sale in sales_db:
                    revenue.append(sale[3])

                for emp in employees_db:
                    salaries.append(emp[2])

                for exp in expenses_db:
                    expenses.append(exp[1])

                total_revenue=sum(revenue)
                total_salary=sum(salaries)
                total_expenses=sum(expenses)+total_salary
                profit=total_revenue-total_expenses

                print("----- FINANCIAL REPORT -----")
                print("Total Revenue:",total_revenue)
                print("Total Salaries:",total_salary)
                print("Total Expenses:",total_expenses)
                print("Net Profit/Loss:",profit)

            elif fn_choice==2:
                exp_name=input("Expense name:")
                exp_amount=int(input("Expense amount:"))
                expenses_db.append([exp_name,exp_amount])

            elif fn_choice==3:
                for exp in expenses_db:
                    print(exp[0],exp[1])

            elif fn_choice==4:
                bills=[]
                for sale in sales_db:
                    bills.append(sale[3])

                if len(bills)>0:
                    print("Total sales:",len(bills))
                    print("Highest sale:",max(bills))
                    print("Lowest sale:",min(bills))
                    print("Average sale:",sum(bills)/len(bills))
                    bills.sort()
                    print("Sorted bills:",bills)
                else:
                    print("No sales recorded")

            elif fn_choice==5:
                break

            else:
                print("Invalid choice")

    if choice==5:break
