import sqlite3

# Connect to Database
conn = sqlite3.connect("inventory.db")
cursor = conn.cursor()

# Create Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    price REAL NOT NULL
)
""")
conn.commit()

# Add Product
def add_product():
    try:
        name = input("Enter Product Name: ")
        quantity = int(input("Enter Quantity: "))
        price = float(input("Enter Price: "))

        cursor.execute(
            "INSERT INTO products (name, quantity, price) VALUES (?, ?, ?)",
            (name, quantity, price)
        )
        conn.commit()
        print("✓ Product Added Successfully!")

    except ValueError:
        print("Invalid input! Enter numbers for quantity and price.")

# View Products
def view_products():
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()

    if not products:
        print("No products found!")
        return

    print("\n--- Product List ---")
    for product in products:
        print(
            f"ID: {product[0]} | Name: {product[1]} | "
            f"Qty: {product[2]} | Price: ₹{product[3]}"
        )

# Update Product
def update_product():
    try:
        pid = int(input("Enter Product ID: "))
        quantity = int(input("Enter New Quantity: "))

        cursor.execute(
            "UPDATE products SET quantity=? WHERE id=?",
            (quantity, pid)
        )

        if cursor.rowcount == 0:
            print("Product ID not found!")
        else:
            conn.commit()
            print("✓ Stock Updated Successfully!")

    except ValueError:
        print("Invalid input!")

# Delete Product
def delete_product():
    try:
        pid = int(input("Enter Product ID to Delete: "))

        cursor.execute("DELETE FROM products WHERE id=?", (pid,))

        if cursor.rowcount == 0:
            print("Product ID not found!")
        else:
            conn.commit()
            print("✓ Product Deleted Successfully!")

    except ValueError:
        print("Invalid Product ID!")

# Search Product
def search_product():
    name = input("Enter Product Name: ")

    cursor.execute(
        "SELECT * FROM products WHERE name LIKE ?",
        ('%' + name + '%',)
    )

    products = cursor.fetchall()

    if products:
        print("\n--- Search Results ---")
        for product in products:
            print(
                f"ID: {product[0]} | Name: {product[1]} | "
                f"Qty: {product[2]} | Price: ₹{product[3]}"
            )
    else:
        print("Product Not Found!")

# Main Menu
while True:
    print("\n===== Inventory Management System =====")
    print("1. Add Product")
    print("2. View Products")
    print("3. Update Stock")
    print("4. Delete Product")
    print("5. Search Product")
    print("6. Exit")

    choice = input("Enter Choice (1-6): ")

    if choice == "1":
        add_product()

    elif choice == "2":
        view_products()

    elif choice == "3":
        update_product()

    elif choice == "4":
        delete_product()

    elif choice == "5":
        search_product()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Please enter a valid choice (1-6).")

conn.close()
