<div align="center">

# 🍗 KFC Corporate Management System

**Run the counter, track stock and close the books from your terminal.**

![Python 3](https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white)
![Interface](https://img.shields.io/badge/Interface-Terminal-222222?style=flat-square)
![Dependencies](https://img.shields.io/badge/Dependencies-None-16834B?style=flat-square)
![Class 11](https://img.shields.io/badge/CBSE-Class_11-C8102E?style=flat-square)

[Quick start](#quick-start) · [First order](#first-order) · [Under the hood](#under-the-hood) · [Debugging checklist](#debugging-checklist)

</div>

A single-file Python project for Class 11 Computer Science. Sell two burgers and you can follow the same order through three departments. Sales prints a bill, Product Management shows two fewer burgers, and Finance counts the payment as revenue.

## Quick start

Open a terminal in the folder containing [main.py](main.py) and run

```bash
python main.py
```

If your system uses `python3`, run `python3 main.py`. No extra packages are required.

| Key | Department | What you can do |
| :-: | --- | --- |
| `1` | Human Resources | Add, view, search for and remove employees |
| `2` | Product Management | Manage menu items, prices at entry and stock levels |
| `3` | Sales | Check stock, issue bills and review sales history |
| `4` | Finance | Record expenses, calculate profit or loss and compare bills |
| `5` | Exit | End the session |

> [!IMPORTANT]
> Records live in memory. Restarting the program restores the starting lists in `main.py`. Changes made during the session disappear.

## First order

Try this demo in a fresh session. All prices are fictional and in Indian rupees.

1. Open **Product Management → View Products**. If `P01` is missing, use **Add Products** to enter `P01`, `Chicken Zinger Burger`, price `199` and stock `30`. Choose **5** to go back.
2. Open **Sales Management → Create order**. Enter `P01` and quantity `2`.

```text
----- KFC BILL -----
Sale ID: 1
Product: Chicken Zinger Burger
Quantity: 2
Total: Rs. 398
--------------------
```

3. Choose **View sales history**. The first sale should read `1 P01 2 398`. Choose **3** to go back.
4. Check **Product Management → View Products**. Stock should now be **28**.
5. Open **Finance → Financial report**. Revenue should be **₹398**.

**Try selling 29 more.** With only 28 left, the program should reject the order. Check that the stock and revenue stay unchanged.

## Under the hood

Each department stores records as nested Python lists. The product ID connects the menu to sales history.

| List | Example record | Fields in order |
| --- | --- | --- |
| `employees_db` | `["E01", "Aarav Annop Mohan", 35000]` | Employee ID, name, salary |
| `products_db` | `["P01", "Chicken Zinger Burger", 199, 30]` | Product ID, name, price, stock |
| `sales_db` | `[1, "P01", 2, 398]` | Sale ID, product ID, quantity, bill total |
| `expenses_db` | `["Electricity", 1200]` | Description, amount |

### How a sale changes two lists

Once the product ID matches and the requested quantity passes the stock check, these lines complete the sale.

```python
total=quantity*prod[2]
prod[3]=prod[3]-quantity
sale_id=len(sales_db)+1
c=[sale_id,prod_id,quantity,total]
sales_db.append(c)
```

`prod` refers to the actual row inside `products_db`. Updating `prod[3]` changes the stock shown in the menu. Saving the bill total separately means a later price change won't rewrite an old sale.

### How Finance works

**Profit or loss = sales revenue − current employee salaries − other recorded expenses**

Finance treats all entries as belonging to one accounting period. Enter stock purchases and other costs manually. Salaries are included automatically, so entering them again as expenses would count them twice.

<details>
<summary><strong>Class 11 Python concepts used</strong></summary>

| Concept | Where it appears |
| --- | --- |
| List creation and nesting | Each employee, product, sale and expense is a list inside another list |
| Indexing and mutability | Read a product's price with `prod[2]` and update stock with `prod[3]` |
| Traversal and linear search | Loop through records to match an ID |
| `append()` and `pop()` | Add records and remove them by position |
| `len()` and `sum()` | Generate sale numbers and calculate totals |
| `min()`, `max()` and `sort()` | Compare bill values while preserving the original sales history |
| `while`, `break` and `for…else` | Navigate menus and detect a missing product |

</details>

## Debugging checklist

- [ ] Fix product removal so it deletes the matched row and stops searching. The current `pop(1)` targets the second row and can raise an error.
- [ ] Ask for the employee ID once per search.
- [ ] Reject duplicate IDs and handle non-numeric input without crashing.
- [ ] Print column headings once per table.

## Future upgrades

- [ ] Support multiple products on one bill.
- [ ] Save and reload records between sessions.

---

*Independent school project. Unaffiliated with KFC.*
