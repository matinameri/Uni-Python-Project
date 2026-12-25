# etelaat az file khoonde mishe
file = open("data.txt")
data = eval(file.read())
file.close()

products = data["products"]
users = data["users"]
orders = data["orders"]


def save():
    file = open("data.txt", "w")
    file.write(str(data))
    file.close()


def number(text):
    value = input(text)
    if value.isdigit():
        return int(value)
    return -1


def find(id):
    for p in products:
        if p["id"] == id:
            return p


def show_products():
    for p in products:
        print(p["id"], p["name"], "Price:", p["price"], "Stock:", p["stock"])


def show_order(order):
    for item in order["items"]:
        print(item)
    print("Total:", order["total"])


def shop(username):
    cart = {}
    while True:
        print()
        print("1.Products 2.Add 3.Cart 4.Buy 5.My orders")
        choice = input("Choice: ")

        total = 0
        items = []
        for id in cart:
            p = find(id)
            total = total + p["price"] * cart[id]
            items.append(p["name"] + " x " + str(cart[id]))

        if choice == "1":
            show_products()
        elif choice == "2":
            id = number("Product ID: ")
            count = number("Count: ")
            p = find(id)
            if p == None or count <= 0:
                print("Kala ya tedad eshtebahe")
            elif cart.get(id, 0) + count > p["stock"]:
                print("Mojoodi kafi nist")
            else:
                cart[id] = cart.get(id, 0) + count
                print("Ezafe shod")
        elif choice == "3":
            show_order({"items": items, "total": total})
        elif choice == "4":
            if cart == {}:
                print("Sabad khalie")
                continue
            show_order({"items": items, "total": total})
            if input("Buy? (y/n): ") == "y":
                for id in cart:
                    p = find(id)
                    p["stock"] = p["stock"] - cart[id]
                orders.append({"user": username, "items": items, "total": total})
                save()
                cart = {}
                print("Kharid anjam shod")
        elif choice == "5":
            for order in orders:
                if order["user"] == username:
                    show_order(order)
        elif choice == "0":
            break


def admin():
    while True:
        print()
        print("1.Products 2.Add 3.Delete 4.Edit 5.Users 6.Orders 0.Logout")
        choice = input("Choice: ")

        if choice == "1":
            show_products()
        elif choice == "2":
            name = input("Name: ")
            price = number("Price: ")
            stock = number("Stock: ")
            if name == "" or price <= 0 or stock < 0:
                print("Etelaat eshtebahe")
                continue
            id = 1
            for p in products:
                if p["id"] >= id:
                    id = p["id"] + 1
            products.append({"id": id, "name": name, "price": price, "stock": stock})
            save()
        elif choice == "3":
            p = find(number("Product ID: "))
            if p == None:
                print("Kala peyda nashod")
            else:
                products.remove(p)
                save()
        elif choice == "4":
            p = find(number("Product ID: "))
            if p == None:
                print("Kala peyda nashod")
                continue
            name = input("New name: ")
            price = number("New price: ")
            stock = number("New stock: ")
            if name == "" or price <= 0 or stock < 0:
                print("Etelaat eshtebahe")
                continue
            p["name"] = name
            p["price"] = price
            p["stock"] = stock
            save()
        elif choice == "5":
            for username in users:
                print(username)
        elif choice == "6":
            for order in orders:
                print("User:", order["user"])
                show_order(order)
        elif choice == "0":
            break


while True:
    print()
    print("1.Admin 2.Login 3.Sign up 0.Exit")
    choice = input("Choice: ")

    if choice == "0":
        break

    username = input("Username: ")
    password = input("Password: ")

    if choice == "1" and username == "admin" and password == "1234":
        admin()
    elif choice == "2" and users.get(username) == password:
        shop(username)
    elif choice == "3" and username != "" and password != "" and username not in users:
        users[username] = password
        save()
        print("Sabtenam shod")
    else:
        print("Eshtebah ast")
