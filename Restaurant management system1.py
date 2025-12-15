import sqlite3
import datetime
import re
conn=sqlite3.connect("restaurant1.db")
c=conn.cursor()
c.execute("PRAGMA FOREIGN_KEY=ON")

# c.execute("""CREATE TABLE IF NOT EXISTS admin(
#         username TEXT  PRIMARY KEY ,
#         password TEXT
# );
# """)
# c.execute("""CREATE TABLE IF NOT EXISTS customer(
#         username TEXT  PRIMARY KEY ,
#         password TEXT
# );
# """)
#
# c.execute("""CREATE TABLE IF NOT EXISTS category(
#        category_id INTEGER  PRIMARY KEY AUTOINCREMENT ,
#        category_name TEXT
#
#
# );
# """)
#
# c.execute("""CREATE TABLE IF NOT EXISTS items(
#         item_id INTEGER PRIMARY KEY AUTOINCREMENT ,
#         item_name TEXT,
#         price REAL,
#         category_id INTEGER,
#         FOREIGN KEY(category_id) REFERENCES category(category_id)
#
# );
# """)
#
#
# c.execute("""CREATE TABLE IF NOT EXISTS order_detail(
#         order_id INTEGER  PRIMARY KEY AUTOINCREMENT,
#         item_id INTEGER,
#         item_name TEXT,
#         quantity INTEGER
#         price REAL,
#         dinning_type TEXT,
#         FOREIGN KEY(item_id) REFERENCES
#         items(item_id)
#
#
# );
# """)
# c.execute("""CREATE TABLE IF NOT EXISTS home_delivery(
#                delivery_id INTEGER PRIMARY KEY AUTOINCREMENT,
#                address TEXT,
#                delivery_charge INTEGER
# );
# """)
# c.execute("""CREATE TABLE IF NOT EXISTS reservation(
#                table_no INTEGER PRIMARY KEY AUTOINCREMENT,
#                customer_name TEXT,
#                reservation_date TEXT NOT NULL,
#                reservation_time TEXT NOT NULL,
#                no_seats INTEGER NOT NULL,
#                user_id TEXT  NOT NULL
#
# );
# """)
#c.execute("ALTER TABLE order_detail ADD COLUMN user_id")
#c.execute("ALTER TABLE order_detail DROP COLUMN delivery_charge")

#c.execute("DELETE FROM customer WHERE username=?",(username,))

def admin_registration():
    print("Welcome ADMIN-REGISTRATION")
    uname = input("enter username:")
    try:
        #check if already exists
     c.execute("SELECT username FROM admin WHERE username=?", (uname,))
     if c.fetchone():
          raise ValueError("username already exists")
    except ValueError:
        print("username already exists")
        return
    try:
     pw = input("Enter password:")
     pattern=r'^(?=.*\d)(?=.*[!@#$%&*]).+$'
     if re.match(pattern,pw):
        pw1 = input("Enter confirm password:")
        if pw == pw1:
          c.execute("INSERT INTO admin(username,password) VALUES(?,?)", (uname, pw))
          conn.commit()
          print("You have successfully registered")
          print("Welcome to Restaurant Menu management system!!!!!")
        else:
         raise ValueError("password not matching")
     else:
         raise ValueError("password must contain at least one digit and one special character")

    except ValueError :
        print("password must contain at least one digit and one special character")

def admin_login():
    print("Welcome ! to ADMIN-LOGIN")
    uname = input("Enter username:")
    pw = input("Enter password:")
    c.execute("SELECT * FROM admin WHERE (username = ? and password=?)", (uname, pw))
    get = c.fetchone()
    if get:
        print("You have successfully logged in")
        print("Welcome to Restaurant Menu management system!!!!!")
        main_menu_admin()

    else:
        print("You have entered wrong password or wrong username")


def customer_registration():
    print("Welcome ! to CUSTOMER-REGISTRATION")
    uname = input("enter username:")
    try:
        # check if already exists
        c.execute("SELECT username FROM customer WHERE username=?", (uname,))
        if c.fetchone():
            raise ValueError("username already exists")
    except ValueError:
        print("username already exists")
        return
    try:
        pw = input("Enter password:")
        pattern = r'^(?=.*\d)(?=.*[!@#$%&*]).+$'
        if re.match(pattern, pw):
            pw1 = input("Enter confirm password:")
            if pw == pw1:
                c.execute("INSERT INTO customer(username,password) VALUES(?,?)", (uname, pw))
                conn.commit()
                print("You have successfully registered")
                print("Welcome to Restaurant Menu management system!!!!!")
            else:
                raise ValueError("password not matching")
        else:
            raise ValueError("password must contain at least one digit and one special character")

    except ValueError:
        print("error:password must contain at least one digit and one special character")

def customer_login():
    print("Welcome ! to CUSTOMER-LOGIN")
    uname = input("Enter username:")
    pw = input("Enter password:")
    c.execute("SELECT * FROM customer WHERE (username = ? and password=?)", (uname, pw))
    get = c.fetchone()
    if get:
        print("You have successfully logged in")
        print("Welcome to Restaurant Menu management system!!!!!")
        main_menu_user()
    else:
        print("You have entered wrong password or wrong username")


def main_menu_login():
    while True:

        choice = input("Do you want to register as 1.admin or 2.customer 3.exit :")

        if choice == "1":
            choice = input("Do you want to  1. Register 2. login ")
            if choice == "1":
                admin_registration()
            elif choice == "2":
                admin_login()
            else:
                print("Wrong choice,Please try again")
        elif choice == "2":
            choice = input("Do you want to enter 1. Register 2. login as customer")
            if choice == "1":
                customer_registration()
            elif choice == "2":
                customer_login()
            else:
                print("Wrong choice,Please try again")
        elif choice == "3":
            print("Thank you for using Restaurant Menu Management System")
        else:
            print("Invalid  choice")

def place_order():
    view_item()

    print("1.Dine-in")
    print("2.Take away")
    print("3.Home delivery")
    dtype = input("please enter dinning type:")
    if dtype == "1":
        print("Dine-in")
        delivery_charge = 0
        address = "-"
        c.execute("INSERT INTO home_delivery ( delivery_charge,address) VALUES(?,?)", (delivery_charge,address))
    elif dtype == "2":
        print("Take away")
        delivery_charge = 0
        address="-"
        c.execute("INSERT INTO home_delivery ( delivery_charge,address) VALUES(?,?)", (delivery_charge,address))
        conn.commit()

    elif dtype == "3":
        print("Home delivery")
        delivery_charge = 30
        address = input("enter address:")
        c.execute("INSERT INTO home_delivery ( delivery_charge,address) VALUES(?,?)", (delivery_charge,address))



    while True:
        userid = input("enter user id:")
        try:
            item_id = int(input("Enter item id:"))
        except ValueError:
            print("item id must be an integer")

        item_name = input("Enter item name:")
        try:
            quantity = int(input("Enter quantity:"))
        except ValueError:
            print("Invalid quantity,quantity must be an integer")
        #try:
           # dtype = input("enter dinning type:")
        #except ValueError:
           # print("Invalid choice,please enter only numbers 1,2,3")

        add_more = input("enter add-more:yes/no:")
        if add_more == "yes":
            item_id=int(input("Enter item id:"))
            quantity=int(input("Enter quantity:"))
        else:
            break

    # fetch from items table
    c.execute("SELECT price FROM items WHERE item_id=?", (item_id,))
    result = c.fetchone()
    if result is None:
        print("items not found in items table!")
        return
    price = result[0]
    item_total = price * quantity
    #inserting order detail
    c.execute("INSERT INTO order_detail(item_id,item_name,quantity,price,dinning_type,user_id) VALUES(?,?,?,?,?,?)",
              (item_id, item_name, quantity, price, dtype, userid))
    conn.commit()
    total_price = item_total

    # fetch last orderid
    c.execute("SELECT last_insert_rowid()")
    order_id = c.fetchone()[0]

    print("Total price is", total_price)
    
    conn.commit()
    print("delivery charge is", delivery_charge)
    print("your are successfully placed order with order_id :", order_id)

def view_bill():
    user_id = input("Enter the user_id")

    print("RESTAURANT BILL")
    print("------------------------------")
    print("user_id :", user_id)
    print("-------------------------------")
    print("date and time:", datetime.date.today())

    print("--------------------------------")
    # fetch last order dinning type
    c.execute("SELECT dinning_type FROM order_detail WHERE user_id=? ORDER BY order_id DESC LIMIT 1", (user_id,))
    order = c.fetchone()
    if not order:
        print("no order")
        return
    dinning_type = order[0]
    c.execute("SELECT price FROM items WHERE item_id=?", (user_id,))

    c.execute("SELECT order_id,item_id,item_name,price,quantity FROM order_detail where user_id=?", (user_id,))
    data = c.fetchall()

    for row in data:  # print(row[0],row[1],row[2],row[3],row[4])

        print("order_id       :", row[0])
        print("item_id        :", row[1])
        print("Item name      :", row[2])
        print(" price         :", row[3])
        print("quantity       :", row[4])

    # fetch price and quantity
    c.execute("SELECT price,quantity FROM order_detail where user_id=?", (user_id,))
    bill = c.fetchall()
    item_total = 0
    for row in bill:
        item_total += row[0] * row[1]

    print("--------------------------------")
    print("total price  :", item_total)
    print("------------------------------------------")
    print("Thank you!,Visit again")
    print("------------------------------------------")
    print("---------******************---------------")

    # fetch delivery details only for home delivery
    if dinning_type == "3":
        c.execute("SELECT delivery_id FROM home_delivery ORDER BY delivery_id DESC LIMIT 1 ")
        last_id = c.fetchone()[0]
        # fetch address
        c.execute("SELECT address FROM home_delivery WHERE delivery_id=?", (last_id,))
        address = c.fetchone()[0]

        # fetch last delivery_id
        c.execute("SELECT delivery_id FROM home_delivery ORDER BY delivery_id DESC LIMIT 1 ")
        last_id = c.fetchone()[0]

        # fetch delivery_charge
        c.execute("SELECT delivery_charge FROM home_delivery WHERE delivery_id=?", (last_id,))
        delivery_charge = c.fetchone()[0]

        grand_total = item_total + delivery_charge
        print("delivered to:", address)
        print("------------------------------------------")
        print("delivery charge is:", delivery_charge)
        print("Grand Total:  ", grand_total)
        print("------------------------------------------")
        print("Thank you!,Visit again")
        print("------------------------------------------")
        print("---------******************---------------")

def reservation():

    user_id = input("Enter the user_id:")
     #check user exists
    c.execute("SELECT 1 FROM customer WHERE username=?", (user_id,))
    if c.fetchone() is None:
      print("check your user name,or if you are new user, register first ")
      return
    cname = input("Enter the customer name:")
    try:
      date = input("Enter the reservation date(DD/MM/YYYY):")
    except ValueError:
      print("please enter date  DD/MM/YYYY")
    try:
     time = input("Enter the reservation time(HH:MM):")
     h,m= time.split(":")
     h=int(h)
     m=int(m)
     if h>23 or m>59:
      print("please enter a valid time")
      return
    except ValueError:
        print("Invalid time!Please enter a valid time ")

    n_seats = int(input("Enter the number of seats:"))
    c.execute("INSERT INTO reservation (user_id,customer_name,reservation_date,reservation_time,no_seats) VALUES(?,?,?,?,?)",
        (user_id, cname, date, time, n_seats))

    conn.commit()
    # fetch table number
    c.execute("SELECT table_no FROM reservation ORDER BY table_no DESC LIMIT 1 ")
    try:
     table_number = c.fetchone()[0]
     print("Your reservation is successful!!!,table number is:", table_number)
    except ValueError:
         print(" Error:seats must be a number")


def main_menu_user():
    print("Welcome to Restaurant Menu system_USER!!!!!")
    while True:
        print("Welcome to Restaurant Menu management system_USER!!!!!")
        print("1.view_item")
        print("2.place_order")
        print("3.view bill")
        print("4.reservation")
        print("5.logout")
        choice = input("Please select your option:")
        if choice == "1":
         view_item()
        elif choice == "2":
         place_order()
        elif choice == "3":
          view_bill()
        elif choice=="4":
          reservation()
        elif choice=="5":
            log_out()
        else:
            print("invalid choice")

def add_category():
    cname=input("Enter category name:")
    c.execute("INSERT INTO category(category_name) VALUES(?)", (cname, ))
    conn.commit()
    print("You have successfully added category")


def add_new_item():

     item_name = input("Enter item name:")
     price = float(input("Enter price:"))
     cid = input("Enter category id:")
     c.execute("INSERT INTO items(item_name,price,category_id) VALUES(?,?,?)", (item_name, price,cid))
     conn.commit()
     print("You have successfully added a new item")

def update_item():
    item_id = int(input("enter itemid:"))
    new_price = float(input("Enter new price:"))
    c.execute(" UPDATE items SET  price=? WHERE item_id=? ",(new_price,item_id))

    conn.commit()
    print("You have successfully updated item")

def delete_item():
    item_id = int(input("enter item id:"))
    # item_name=input("Enter item name:")
    # price = float(input("Enter price:"))
    # cname=input("Enter category name:")
    c.execute("SELECT * FROM items WHERE item_id=?", (item_id,))
    item1=c.fetchone()
    if item1:
        c.execute("DELETE FROM items WHERE item_id=?", (item_id,))
        conn.commit()
        print("You have successfully deleted item")
    else:
        print("Item_id not found")
        conn.close()

def view_item():

    c.execute("SELECT * FROM items ")
    print("******** MENU **********")
    print("item_id|item_name|price|category_id")
    for i in c.fetchall():
        print(i)

def log_out():
    print("You have successfully logged out")
    exit()

def main_menu_admin():
    print("Welcome to Restaurant Menu system_ADMIN!!!!!")

    while True:
        print("1.add category name")
        print("2. add new item")
        print("3. update item")
        print("4. view menu")
        print("5. delete item")
        print("6. logout")
        choice = input("Please select your option:")
        if choice == "1":
            add_category()
        elif choice == "2":
            add_new_item()
        elif choice == "3":
            update_item()
        elif choice == "4":
            view_item()
        elif choice == "5":
            delete_item()
        elif choice == "6":
            log_out()
        else:
         print("Wrong choice,Please try again")
main_menu_login()

