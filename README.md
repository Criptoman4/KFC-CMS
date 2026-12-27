<div align="center">

# 🍗 KFC Corporate Management System

**Class XI Computer Science Project Report**

Abhishek J Nair and Niranjan Prakash · 2026–27

![Python 3](https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white)
![Interface](https://img.shields.io/badge/Interface-Terminal-222222?style=flat-square)
![Dependencies](https://img.shields.io/badge/Dependencies-None-16834B?style=flat-square)
![Class 11](https://img.shields.io/badge/CBSE-Class_11-C8102E?style=flat-square)

[Quick start](#quick-start) · [Departments](#departments) · [Walkthrough](#terminal-walkthrough) · [Lists](#how-the-lists-work) · [Tests](#test-results) · [Source](#source-code)


**[Download the 10-page project report (PDF)](KFC-CMS-10-Pages.pdf)** — terminal outputs, complete source code, and Python concepts.

</div>

A restaurant starts with 30 burgers at ₹199 each. A customer orders two. The cashier needs a bill for **₹398**, the kitchen needs to know there are **28 burgers left**, and the manager needs the sale in the financial report. We built a Python program that does all three when the cashier enters a product ID and a quantity.

## Aim and objectives

Our aim was to use the list operations from Class XI to manage one restaurant from the terminal. We wanted to enter product details once and reuse them across departments.

- Find employees and products by ID.
- Check stock before recording a sale.
- Print a receipt and update the correct product row.
- Compare the financial report with calculations done by hand.

## Quick start

You need Python 3 and a terminal. The program uses no external packages. If you already have [main.py](main.py), open its folder and run `python main.py`. To get a fresh copy with Git, run

```bash
git clone https://github.com/Criptoman4/KFC-CMS.git
cd KFC-CMS
python main.py
```

Use `python3 main.py` if your system calls Python 3 `python3`.

```text
KFC CORPORATE MANAGEMENT
1.Human Resource
2.Product Management
3.Sales Management
4.Finance
5.Exit
Enter department:
```

### First order

For a quick demo, enter `3` → `1` → `P01` → `2`, pressing Enter after each value. This selects Sales, creates an order and sells two Chicken Zinger Burgers.

```text
----- KFC BILL -----
Sale ID: 1
Product: Chicken Zinger Burger
Quantity: 2
Total: Rs. 398
--------------------
```

Choose `2` in Sales to see the bill in the history. Choose `3` to return to the main menu, then `2` → `1` to check the remaining stock. The last number on the P01 row should be **28**.

> [!IMPORTANT]
> Records stay in memory for one run. Restarting resets the 15 products and clears employees, sales and expenses. Restart once before following the full walkthrough if you tried the quick demo.

## Departments

| Main menu | Submenu choices | Back |
| --- | --- | :---: |
| `1` Human Resources | `1` View employees · `2` Add employee · `3` Remove employee · `4` Search employee | `5` |
| `2` Product Management | `1` View products · `2` Add products · `3` Remove product · `4` Update stock | `5` |
| `3` Sales Management | `1` Create order · `2` View sales history | `3` |
| `4` Finance | `1` Financial report · `2` Add expense · `3` View expenses · `4` Sales statistics | `5` |

On the **main menu**, `5` exits the program. Use whole numbers for all menu choices, quantities and amounts. Prices are illustrative and in Indian rupees.

> [!WARNING]
> Product removal currently deletes the second row and can crash the program. Save that test for a separate run. See [the debugging notes](#debugging-checklist).

<details>
<summary><strong>View all 15 starting products</strong></summary>

| ID | Product | Price | Stock |
| --- | --- | ---: | ---: |
| `P01` | Chicken Zinger Burger | ₹199 | 30 |
| `P02` | Classic Chicken Burger | ₹149 | 25 |
| `P03` | Double Down Burger | ₹249 | 15 |
| `P04` | Hot and Crispy Chicken | ₹129 | 40 |
| `P05` | Chicken Bucket 8pc | ₹699 | 20 |
| `P06` | Chicken Popcorn | ₹179 | 35 |
| `P07` | Chicken Strips 3pc | ₹149 | 30 |
| `P08` | French Fries | ₹99 | 50 |
| `P09` | Chicken Roll | ₹139 | 25 |
| `P10` | Rice Bowl | ₹199 | 20 |
| `P11` | Pepsi | ₹59 | 60 |
| `P12` | 7UP | ₹59 | 60 |
| `P13` | Chocolate Brownie | ₹89 | 20 |
| `P14` | Veg Zinger Burger | ₹159 | 15 |
| `P15` | Zinger Meal Combo | ₹299 | 20 |

</details>

## Terminal walkthrough

Expand a step to see the main menu, the numbers we entered, the submenu and the result. These are text transcripts of the running program. The prompts keep the spelling and spacing from the code.

Run **steps 01–13** in one session. Use **Back** between steps to return to the main menu. Step 13 exits. Run **steps 14–16** separately after restarting.

The original report used an empty product list. This version already includes P01 and P08, so we add **P16** to demonstrate product entry without duplicating an ID.

### Human Resources

We added one employee using a small test salary of ₹500. Entering `e01` and `arjun` gives the stored row `["E01", "Arjun", 500]`. The search checks the first field of each row.

<details>
<summary><strong>01. HR → Add employee → View employees</strong></summary>

```text
KFC CORPORATE MANAGEMENT
1.Human Resource
2.Product Management
3.Sales Management
4.Finance
5.Exit
Enter department:1
1.View employees
2.Add employee
3.Remove Employee
4.Search employeE
5. back
Enter choice:2
Enter no of employees:1
Employee ID: e01
Employee Name: arjun
Employee Salary500
1.View employees
2.Add employee
3.Remove Employee
4.Search employeE
5. back
Enter choice:1
Emp_ID Emp_name Emp_sal
E01 Arjun 500
```

</details>

<details>
<summary><strong>02. HR → Search employee → E01</strong></summary>

```text
KFC CORPORATE MANAGEMENT
1.Human Resource
2.Product Management
3.Sales Management
4.Finance
5.Exit
Enter department:1
1.View employees
2.Add employee
3.Remove Employee
4.Search employeE
5. back
Enter choice:4
Employee ID: E01
Employee found
['E01', 'Arjun', 500]
```

</details>

### Product Management

We added Lemonade as P16 at ₹49 with 20 units. Before taking orders we checked that the menu showed 30 burgers and 50 portions of French Fries.

<details>
<summary><strong>03. Products → Add products → P16 → View products</strong></summary>

```text
KFC CORPORATE MANAGEMENT
1.Human Resource
2.Product Management
3.Sales Management
4.Finance
5.Exit
Enter department:2
1. View Producrs
2. Add Products
3.Remove Product
4.Update stock
5.Back
Enter choice: 2
Product ID:P16
Product Name:Lemonade
Product Price:49
Product Stock:20
1. View Producrs
2. Add Products
3.Remove Product
4.Update stock
5.Back
Enter choice: 1
product ID product name price stock
P01 Chicken Zinger Burger 199 30
product ID product name price stock
P02 Classic Chicken Burger 149 25
product ID product name price stock
P03 Double Down Burger 249 15
product ID product name price stock
P04 Hot and Crispy Chicken 129 40
product ID product name price stock
P05 Chicken Bucket 8pc 699 20
product ID product name price stock
P06 Chicken Popcorn 179 35
product ID product name price stock
P07 Chicken Strips 3pc 149 30
product ID product name price stock
P08 French Fries 99 50
product ID product name price stock
P09 Chicken Roll 139 25
product ID product name price stock
P10 Rice Bowl 199 20
product ID product name price stock
P11 Pepsi 59 60
product ID product name price stock
P12 7UP 59 60
product ID product name price stock
P13 Chocolate Brownie 89 20
product ID product name price stock
P14 Veg Zinger Burger 159 15
product ID product name price stock
P15 Zinger Meal Combo 299 20
product ID product name price stock
P16 Lemonade 49 20
```

</details>

<details>
<summary><strong>04. Products → View products → Check opening stock</strong></summary>

```text
KFC CORPORATE MANAGEMENT
1.Human Resource
2.Product Management
3.Sales Management
4.Finance
5.Exit
Enter department:2
1. View Producrs
2. Add Products
3.Remove Product
4.Update stock
5.Back
Enter choice: 1
product ID product name price stock
P01 Chicken Zinger Burger 199 30
product ID product name price stock
P02 Classic Chicken Burger 149 25
product ID product name price stock
P03 Double Down Burger 249 15
product ID product name price stock
P04 Hot and Crispy Chicken 129 40
product ID product name price stock
P05 Chicken Bucket 8pc 699 20
product ID product name price stock
P06 Chicken Popcorn 179 35
product ID product name price stock
P07 Chicken Strips 3pc 149 30
product ID product name price stock
P08 French Fries 99 50
product ID product name price stock
P09 Chicken Roll 139 25
product ID product name price stock
P10 Rice Bowl 199 20
product ID product name price stock
P11 Pepsi 59 60
product ID product name price stock
P12 7UP 59 60
product ID product name price stock
P13 Chocolate Brownie 89 20
product ID product name price stock
P14 Veg Zinger Burger 159 15
product ID product name price stock
P15 Zinger Meal Combo 299 20
product ID product name price stock
P16 Lemonade 49 20
```

</details>

### Sales and stock checks

We tried three orders in sequence. The middle attempt tests whether the program rejects an order that exceeds available stock by just one unit.

| Product | Requested | Before | After | Result |
| --- | ---: | ---: | ---: | --- |
| P01 Chicken Zinger Burger | 2 | 30 | 28 | Sale 1 for ₹398 |
| P01 Chicken Zinger Burger | 29 | 28 | 28 | Rejected, no bill |
| P08 French Fries | 3 | 50 | 47 | Sale 2 for ₹297 |

<details>
<summary><strong>05. Sales → Create order → P01 × 2 → First receipt</strong></summary>

```text
KFC CORPORATE MANAGEMENT
1.Human Resource
2.Product Management
3.Sales Management
4.Finance
5.Exit
Enter department:3
1. Create order
2. View sales history
3. Back
Enter choice: 1
P01 Chicken Zinger Burger 199 30
P02 Classic Chicken Burger 149 25
P03 Double Down Burger 249 15
P04 Hot and Crispy Chicken 129 40
P05 Chicken Bucket 8pc 699 20
P06 Chicken Popcorn 179 35
P07 Chicken Strips 3pc 149 30
P08 French Fries 99 50
P09 Chicken Roll 139 25
P10 Rice Bowl 199 20
P11 Pepsi 59 60
P12 7UP 59 60
P13 Chocolate Brownie 89 20
P14 Veg Zinger Burger 159 15
P15 Zinger Meal Combo 299 20
P16 Lemonade 49 20
Enter Product ID:P01
Enter quantity:2
----- KFC BILL -----
Sale ID: 1
Product: Chicken Zinger Burger
Quantity: 2
Total: Rs. 398
--------------------
```

</details>

<details>
<summary><strong>06. Sales → Create order → P01 × 29 → Insufficient stock</strong></summary>

```text
KFC CORPORATE MANAGEMENT
1.Human Resource
2.Product Management
3.Sales Management
4.Finance
5.Exit
Enter department:3
1. Create order
2. View sales history
3. Back
Enter choice: 1
P01 Chicken Zinger Burger 199 28
P02 Classic Chicken Burger 149 25
P03 Double Down Burger 249 15
P04 Hot and Crispy Chicken 129 40
P05 Chicken Bucket 8pc 699 20
P06 Chicken Popcorn 179 35
P07 Chicken Strips 3pc 149 30
P08 French Fries 99 50
P09 Chicken Roll 139 25
P10 Rice Bowl 199 20
P11 Pepsi 59 60
P12 7UP 59 60
P13 Chocolate Brownie 89 20
P14 Veg Zinger Burger 159 15
P15 Zinger Meal Combo 299 20
P16 Lemonade 49 20
Enter Product ID:P01
Enter quantity:29
Invalid quantity or insufficient stock
```

</details>

<details>
<summary><strong>07. Sales → Create order → P08 × 3 → Second receipt</strong></summary>

```text
KFC CORPORATE MANAGEMENT
1.Human Resource
2.Product Management
3.Sales Management
4.Finance
5.Exit
Enter department:3
1. Create order
2. View sales history
3. Back
Enter choice: 1
P01 Chicken Zinger Burger 199 28
P02 Classic Chicken Burger 149 25
P03 Double Down Burger 249 15
P04 Hot and Crispy Chicken 129 40
P05 Chicken Bucket 8pc 699 20
P06 Chicken Popcorn 179 35
P07 Chicken Strips 3pc 149 30
P08 French Fries 99 50
P09 Chicken Roll 139 25
P10 Rice Bowl 199 20
P11 Pepsi 59 60
P12 7UP 59 60
P13 Chocolate Brownie 89 20
P14 Veg Zinger Burger 159 15
P15 Zinger Meal Combo 299 20
P16 Lemonade 49 20
Enter Product ID:P08
Enter quantity:3
----- KFC BILL -----
Sale ID: 2
Product: French Fries
Quantity: 3
Total: Rs. 297
--------------------
```

</details>

<details>
<summary><strong>08. Sales → View sales history → Two completed orders</strong></summary>

```text
KFC CORPORATE MANAGEMENT
1.Human Resource
2.Product Management
3.Sales Management
4.Finance
5.Exit
Enter department:3
1. Create order
2. View sales history
3. Back
Enter choice: 2
Sale ID Product ID Quantity Total
1 P01 2 398
2 P08 3 297
```

</details>

<details>
<summary><strong>09. Products → View products → Check remaining stock</strong></summary>

```text
KFC CORPORATE MANAGEMENT
1.Human Resource
2.Product Management
3.Sales Management
4.Finance
5.Exit
Enter department:2
1. View Producrs
2. Add Products
3.Remove Product
4.Update stock
5.Back
Enter choice: 1
product ID product name price stock
P01 Chicken Zinger Burger 199 28
product ID product name price stock
P02 Classic Chicken Burger 149 25
product ID product name price stock
P03 Double Down Burger 249 15
product ID product name price stock
P04 Hot and Crispy Chicken 129 40
product ID product name price stock
P05 Chicken Bucket 8pc 699 20
product ID product name price stock
P06 Chicken Popcorn 179 35
product ID product name price stock
P07 Chicken Strips 3pc 149 30
product ID product name price stock
P08 French Fries 99 47
product ID product name price stock
P09 Chicken Roll 139 25
product ID product name price stock
P10 Rice Bowl 199 20
product ID product name price stock
P11 Pepsi 59 60
product ID product name price stock
P12 7UP 59 60
product ID product name price stock
P13 Chocolate Brownie 89 20
product ID product name price stock
P14 Veg Zinger Burger 159 15
product ID product name price stock
P15 Zinger Meal Combo 299 20
product ID product name price stock
P16 Lemonade 49 20
```

</details>

### Finance and exit

We entered ₹60 for electricity. Finance reads salaries from the employee list automatically. Entering the salary again under expenses would count it twice.

<details>
<summary><strong>10. Finance → Add expense → Electricity → View expenses</strong></summary>

```text
KFC CORPORATE MANAGEMENT
1.Human Resource
2.Product Management
3.Sales Management
4.Finance
5.Exit
Enter department:4
1.Financial report
2.Add expense
3.View expenses
4.Sales statistics
5.Back
Enter choice:2
Expense name:Electricity
Expense amount:60
1.Financial report
2.Add expense
3.View expenses
4.Sales statistics
5.Back
Enter choice:3
Electricity 60
```

</details>

<details>
<summary><strong>11. Finance → Financial report → Check profit</strong></summary>

```text
KFC CORPORATE MANAGEMENT
1.Human Resource
2.Product Management
3.Sales Management
4.Finance
5.Exit
Enter department:4
1.Financial report
2.Add expense
3.View expenses
4.Sales statistics
5.Back
Enter choice:1
----- FINANCIAL REPORT -----
Total Revenue: 695
Total Salaries: 500
Total Expenses: 560
Net Profit/Loss: 135
```

</details>

<details>
<summary><strong>12. Finance → Sales statistics → Compare the bills</strong></summary>

```text
KFC CORPORATE MANAGEMENT
1.Human Resource
2.Product Management
3.Sales Management
4.Finance
5.Exit
Enter department:4
1.Financial report
2.Add expense
3.View expenses
4.Sales statistics
5.Back
Enter choice:4
Total sales: 2
Highest sale: 398
Lowest sale: 297
Average sale: 347.5
Sorted bills: [297, 398]
```

</details>

<details>
<summary><strong>13. Finance → Back → Exit the program</strong></summary>

```text
KFC CORPORATE MANAGEMENT
1.Human Resource
2.Product Management
3.Sales Management
4.Finance
5.Exit
Enter department:4
1.Financial report
2.Add expense
3.View expenses
4.Sales statistics
5.Back
Enter choice:5
KFC CORPORATE MANAGEMENT
1.Human Resource
2.Product Management
3.Sales Management
4.Finance
5.Exit
Enter department:5
$
```

</details>

### Checking the figures by hand

| Entry | Calculation | Amount |
| --- | --- | ---: |
| Burgers | 2 × ₹199 | ₹398 |
| French Fries | 3 × ₹99 | ₹297 |
| **Revenue** | ₹398 + ₹297 | **₹695** |
| Total expenses | ₹500 salary + ₹60 electricity | ₹560 |
| **Profit for this session** | ₹695 − ₹560 | **₹135** |
| Average bill | ₹695 ÷ 2 | ₹347.50 |

The highest bill was ₹398 and the lowest was ₹297. The sorted list is `[297, 398]`. Sales history still shows the ₹398 bill first.

The program treats all entries as part of one accounting period. It uses the current employee list each time Finance runs. Removing an employee changes the salary total. Ingredient purchases and other costs must be entered manually.

### Additional tests

Start the second run by repeating step 01 to add E01. Then run steps 14–16 in order. The examples below use the original 15 products. We ran the product removal test last because it ends the session with an error.

<details>
<summary><strong>14. HR → Remove employee → E01</strong></summary>

```text
KFC CORPORATE MANAGEMENT
1.Human Resource
2.Product Management
3.Sales Management
4.Finance
5.Exit
Enter department:1
1.View employees
2.Add employee
3.Remove Employee
4.Search employeE
5. back
Enter choice:3
Employee ID: E01
Removing employee: Arjun
```

</details>

<details>
<summary><strong>15. Products → Update stock → Set P01 to 40 → View products</strong></summary>

```text
KFC CORPORATE MANAGEMENT
1.Human Resource
2.Product Management
3.Sales Management
4.Finance
5.Exit
Enter department:2
1. View Producrs
2. Add Products
3.Remove Product
4.Update stock
5.Back
Enter choice: 4
Product ID:P01
Enter new stock:40
Stock Updated
1. View Producrs
2. Add Products
3.Remove Product
4.Update stock
5.Back
Enter choice: 1
product ID product name price stock
P01 Chicken Zinger Burger 199 40
product ID product name price stock
P02 Classic Chicken Burger 149 25
product ID product name price stock
P03 Double Down Burger 249 15
product ID product name price stock
P04 Hot and Crispy Chicken 129 40
product ID product name price stock
P05 Chicken Bucket 8pc 699 20
product ID product name price stock
P06 Chicken Popcorn 179 35
product ID product name price stock
P07 Chicken Strips 3pc 149 30
product ID product name price stock
P08 French Fries 99 50
product ID product name price stock
P09 Chicken Roll 139 25
product ID product name price stock
P10 Rice Bowl 199 20
product ID product name price stock
P11 Pepsi 59 60
product ID product name price stock
P12 7UP 59 60
product ID product name price stock
P13 Chocolate Brownie 89 20
product ID product name price stock
P14 Veg Zinger Burger 159 15
product ID product name price stock
P15 Zinger Meal Combo 299 20
```

</details>

<details>
<summary><strong>16. Products → Remove product → P01 → Failed test</strong></summary>

```text
KFC CORPORATE MANAGEMENT
1.Human Resource
2.Product Management
3.Sales Management
4.Finance
5.Exit
Enter department:2
1. View Producrs
2. Add Products
3.Remove Product
4.Update stock
5.Back
Enter choice: 3
Product ID:P01
Removing product
Traceback (most recent call last):
  File "main.py", line 113, in <module>
    if products_db[i][0]==prod_id:
       ~~~~~~~~~~~^^^
IndexError: list index out of range
```

</details>

## How the lists work

Each list contains rows. The first index selects a row and the second index selects a field. For example, `products_db[0][3]` gives the stock of the first product. Both indices start at zero.

| List | Example row from the walkthrough | Fields in order |
| --- | --- | --- |
| `employees_db` | `["E01", "Arjun", 500]` | ID, name, salary |
| `products_db` | `["P01", "Chicken Zinger Burger", 199, 30]` | ID, name, price, stock |
| `sales_db` | `[1, "P01", 2, 398]` | Sale ID, product ID, quantity, total |
| `expenses_db` | `["Electricity", 60]` | Description, amount |

For example, the first row of `products_db` starts as `["P01", "Chicken Zinger Burger", 199, 30]`. After the first sale, only the stock field changes to `28`.

The four lists are created before the main `while` loop so returning to the menu keeps the records. Each department has an inner loop. Its `break` returns control to the main menu.

### Adding an employee

```python
emp_id=input("Employee ID: ").upper()
emp_nm=input("Employee Name: ").title()
emp_sal=int(input("Employee Salary"))
c=[emp_id, emp_nm,emp_sal]
employees_db.append(c)
```

The program creates one list per employee. Calling `append(c)` keeps the ID, name and salary together as one record.

### Updating stock

```python
prod_id=input("Product ID:").upper()
for prod in products_db:
    if prod[0]==prod_id:
        prod[3]=int(input("Enter new stock:"))
        print("Stock Updated")
```

Stock updates replace the current quantity. If there are 30 burgers and the kitchen makes 10 more, enter `40`. Entering `10` would set the stock to 10.

### How a sale changes two lists

```python
quantity=int(input("Enter quantity:"))
if quantity>prod[3] or quantity<=0:
    print("Invalid quantity or insufficient stock")
else:
    total=quantity*prod[2]
    prod[3]=prod[3]-quantity
    sale_id=len(sales_db)+1
    c=[sale_id,prod_id,quantity,total]
    sales_db.append(c)
```

The variable `prod` refers to a row inside `products_db`. Changing `prod[3]` updates that row directly. The receipt total is stored in `sales_db`, so a later price change cannot rewrite an old bill. The product ID identifies the item and the sale ID identifies the transaction.

### How Finance works

```python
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
```

The three temporary lists contain `[398, 297]`, `[500]` and `[60]` in our example. Finance adds each list separately. The statistics option checks that at least one sale exists before calculating the average, highest and lowest bills.

<details>
<summary><strong>See how the program sorts bills without changing sales history</strong></summary>

```python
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
```

</details>

### Class XI Python concepts

| Concept | Where we used it |
| --- | --- |
| List creation and nesting | Store several fields in each employee, product, sale and expense row |
| Indexing and mutability | Read a price at index 2 and change the stock at index 3 |
| Traversal and linear search | Compare each row's first field with a requested ID |
| `range()`, `len()` and `pop()` | Find the position of an employee and remove that row |
| `append()` | Add a new employee, product, sale or expense |
| `sum()`, `min()` and `max()` | Calculate totals and find the smallest and largest bills |
| `sort()` | Sort a separate list of amounts while preserving the sequence of sales |
| `while`, `break` and `for…else` | Navigate menus, stop after a match and report an unknown product |

## Test results

Each test uses a fresh session where needed. We checked both what appeared on screen and what happened to the stored records.

| Test | Expected behaviour | Observed result | Status |
| --- | --- | --- | :---: |
| View statistics before a sale | Handle an empty list | `No sales recorded` | Pass |
| Order P99 | Reject an unknown ID | `Product not found` | Pass |
| Order 0 or −1 burgers | Reject a non-positive quantity | No sale recorded | Pass |
| Buy all 30 burgers | Allow the exact remaining stock | ₹5,970 billed, 0 left | Pass |
| Request 29 with 28 left | Reject the order | Stock stays at 28, no extra bill | Pass |
| Remove the only employee | Recalculate payroll | Total salaries ₹0 | Pass |
| Remove P01 | Delete P01 and keep P02 | Removes P02, then raises `IndexError` | Fail |
| Enter `two` as a menu choice | Allow another attempt | Raises `ValueError` | Fail |

## Debugging checklist

**Why does removing P01 fail?** The loop finds P01 at index 0, but [the removal code](main.py#L110-L115) always calls `products_db.pop(1)`. That removes P02. The loop still tries to visit the old final index after the list has become shorter. The transcript in step 16 shortens the local path to `main.py`.

Our proposed correction follows the employee removal logic. This is a suggested fix and is still pending in the program.

```python
for i in range(len(products_db)):
    if products_db[i][0] == prod_id:
        products_db.pop(i)
        break
```

- [ ] Remove the matched product and stop the loop.
- [ ] Ask for the employee ID once before searching. The current prompt repeats for every employee.
- [ ] Reject duplicate IDs, invalid amounts and non-numeric menu choices.
- [ ] Print column headings once per table.

## Future upgrades

- [ ] Use a nested list of items per bill so one customer can order burgers and fries together.
- [ ] Save and reload records between sessions.

## Conclusion

The easiest way to see how the lists connect was to sell two burgers and check the menu again. The stock had changed from 30 to 28 even though we made the change inside Sales. The failed removal test also showed us why we need to check **which row** disappeared, even when the program prints a confirmation.

## Acknowledgement and references

We thank our Computer Science teacher for introducing us to lists. We used ChatGPT to help plan the project, work through Sales and Finance, and prepare the documentation. We checked the program's results against the calculations above.

- NCERT, *Computer Science, Class XI*, Chapter 9, “Lists”.
- Abhishek J Nair and Niranjan Prakash, [KFC-CMS](https://github.com/Criptoman4/KFC-CMS). The terminal examples use the program in this repository.
- The prices, stock figures and payroll amounts are fictional. This is an independent school project, unaffiliated with KFC.

## Source code

[Open the complete Python program](main.py) or jump directly to a section.

| Section | Source |
| --- | --- |
| Starting lists and main menu | [Lines 1–33](main.py#L1-L33) |
| Human Resources | [Lines 35–83](main.py#L35-L83) |
| Product Management | [Lines 85–128](main.py#L85-L128) |
| Sales and billing | [Lines 136–182](main.py#L136-L182) |
| Finance and exit | [Lines 184–253](main.py#L184-L253) |
