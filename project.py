import mysql.connector 
con=mysql.connector.connect(host="localhost",user="root",password="devi",database='csproject24')
cur=con.cursor()
def createusers():
    query="create table if not exists users(uid int primary key,username varchar(30) not null)"
    cur.execute(query)
    print("user table created successfully")
def create_orders():
    query="create table if not exists orders(oid int primary key auto_increment,uid int not null,pid int not null, pname varchar(30),qty int not null, amount float , gst int not null)"
    cur.execute(query)
    print("orders table created successfully")
def add_user():
    usid=int(input("enter your user id:"))
    usernam=input("enter username:")
    query="INSERT INTO Users  VALUES ({},'{}')".format(usid,usernam)
    cur.execute(query)
    con.commit()
    print("user added successfully")
def update_user():
    usid=int(input("enter user id:"))
    usernam=input("enter the new username:")
    query="update users set username='{}' where uid={}".format(usid,usernam)
    cur.execute(query)
    print("username updated successfully")
    con.commit()
def delete_user():
    usid=int(input("enter customer id to be deleted:"))
    query="delete from users where uid={}".format(usid)
    cur.execute(query)
    print(" customer id deleted successfully")
    con.commit()
def view_products():
    print("CATEGORIES")
    print("1.STATIONARY ITEMS")
    print("2.SPORTS ITEMS")
    print("3.TOYS AND GAMES")
    print("4.HOME APPLIANCES")
    ch=input("enter the no to view products:")
    if ch == "1":
        query="select * from products where  category='stationary' "
        cur.execute(query)
        data=cur.fetchall()
        print("product id , product name , price , available quantity,gst(%),category")
        for i in data:
        print(i)
    elif ch == "2":
        query="select * from products where  category='sports' "
        cur.execute(query)
        data=cur.fetchall()
        print("product id , product name , price , available quantity,gst(%),category")
        for i in data:
        print(i)
    elif ch == "3":
        query="select * from products where  category='toys' "
        cur.execute(query)
        data=cur.fetchall()
        print("product id , product name , price , available quantity,gst(%),category")
        for i in data:
        print(i)
    elif ch == "4":
        query="select * from products where  category='appliances' "
        cur.execute(query)
        data=cur.fetchall()
        print("product id , product name , price , available quantity,gst(%),category")
        for i in data:
        print(i)
def view_product_details():
    prid=int(input("enter product id to view details:"))
    q1="select * from products where pid={}".format(prid)
    data=cur.fetchone()
    print("product id:",prid)
    print("product name:",data[1])
    print("price:",data[2])
    print("available quantity:",data[3])
    print("gst(%):",data[4])
    print("category:",data[5])
def place_order():
    usid=int(input("enter userid:"))
    prid=int(input("enter the productid of the product to be purchased:"))
    qtneed=int(input("enter the quantity needed:"))
    q1="select pname,price,available_qty, gst from products where pid={}".format(prid)
    cur.execute(q1)
    product=cur.fetchone()
    pnam=product[0]
    prices=product[1]
    aqty=product[2]
    tax=product[3]
    if qtneed < aqty:
        amt=prices * qtneed
        print("product available")
        print("price:",amt)
        ch=input("enter YES to confirm order:")
        if ch.lower()=="yes":
            q2="insert into orders(uid,pid,pname,qty,amount,gst)values({},{},'{}',{},{},{})".format(usid,prid,pnam,qtneed,amt,tax)
            cur.execute(q2)
            con.commit()
            newqt=aqty-qtneed
            q3="update products set available_qty={} where pid={}".format(newqt,prid)
            cur.execute(q3)
            con.commit()
            print("order placed successful")
            print("THANK YOU!")
            print("VISIT AGAIN!")
        else:
            print("THANK YOU!")
            print("VISIT AGAIN!")
    else:
        print("quantity not available ")
        print("try again later")
        print("THANK YOU!")
        print("VISIT AGAIN!")
        
def view_orders():
    usid=int(input("enter user id:"))
    query="select * from orders where uid={}".format(usid)
    cur.execute(query)
    order=cur.fetchall()
    print("order id ,user id, product id,product name, quantity , amount,gst(%)")
    for i in order:
        print(i)
def generate_bill():
    usid=int(input("enter user id:"))
    query="select * from orders where uid={}".format(usid)
    cur.execute(query)
    order=cur.fetchall()
    print("order id , user id,product id, product name, quantity , amount,gst(%)")
    for i in order:
        print(i)
    q2="select amount,gst from orders where uid={}".format(usid)
    cur.execute(q2)
    data=cur.fetchall()
    tot=0
    for i in data:
        tax=(i[1]/100)*i[0]
        amt=tax + i[0]
        tot=tot + amt
    print("Total amount to be PAID=",total,"Rupees")
    ch=input("enter YES to confirm payment:")
    if ch.lower()=="yes":
        print("PAYMENT SUCCESSFUL")
        print("THANK YOU")
        print("VISIT AGAIN")
    else:
        print("*****")
        print("order unsuccessful")
        print("visit again")
def cancel_order():
    usid=int(input("enter user id;"))
    q1="select * from orders where uid={}".format(usid)
    cur.execute(q1)
    data=cur.fetchall()
    print("order id,userid,product id,productname,quantity, amount, gst(%)")
    for i in data:
        print(i)
    orid=int(input("enter order id  of the order to be canceled:"))
    q2="delete from orders where oid={}".format(orid)
    cur.execute(q2)
    con.commit()
def update_order():
    usid=int(input("enter user id;"))
    q1="select * from orders where uid={}".format(usid)
    cur.execute(q1)
    data=cur.fetchall()
    print("order id,userid,product id,productname,quantity, amount, gst(%)")
    for i in data:
        print(i)
    orid=int(input("enter order id to update the quantity:"))
    qt=int(input("enter the quantity needed:"))
    q2="select pid from orders where oid={}".format(orid)
    cur.execute(q2)
    data=cur.fetchone()
    prid=data[0]
    q3="select available_qty,price from products where pid={}".format(prid)
    cur.execute(q3)
    product=cur.fetchone()
    aqty=product[0]
    pricee=product[1]
    if qt<aqty:
        amt=pricee*qt
        print("quantity available")
        print("amount=",amt)
        ch="proceed YES to update order:"
        if ch.lower()=="yes":
            q4="update orders set qty={} and amount={} where oid={}".format(qt,amt)
            cur.execute(q4)
            con.commit()
            nqty=aqty-qt
            q5="update products set available_qty={} where pid={}".format(nqty,prid)
            cur.execute(q5)
            con.commit()
            print("order updated successfully")
        else:
            print("thank you vist again")
    else:
        print("stock not available")
        print("try again later")
def filter_products_by_price():
    min_price = float(input("Enter minimum price: "))
    max_price = float(input("Enter maximum price: "))
    query = "SELECT * FROM products WHERE price BETWEEN {} AND {}".format(min_price, max_price)
    cur.execute(query)
    data = cur.fetchall()
    if data:
        print("Product ID, Product Name, Price, Available Quantity, GST (%), Category")
        for product in data:
            print(product)
    else:
        print("No products found within that price range.")

    print("1.ADD USER")
    print("2.UPDATE USER")
    print("3.DELETE USER")
    print("4.VIEW PRODUCTS")
    print("5.PLACE ORDER")
    print("6.CANCEL ORDER")
    print("7.VIEW ORDERS")
    print("8.UPDATE ORDERS")
    print("9.GENERATE BILL")
    print("10.EXIT")
    ch=input("enter the no from menu to perform task:")
    if ch== "1":
        add_user()
    elif ch=="2":
        update_user()
    elif ch=="3":
        delete_user()
    elif ch=="4":
        view_products()
    elif ch=="5":
        place_order()
    elif ch=="6":
       cancel_order()
    elif ch=="7":
        view_orders()
    elif ch=="8":
       update_order()
    elif ch=="9":
        generate_bill()
    elif ch=="10":
        print("THANK YOU")
        print("VISIT AGAIN")
        break
    else:
        print("THANK YOU")
        print("VISIT AGAIN")
        break
