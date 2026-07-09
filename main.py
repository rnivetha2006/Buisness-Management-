class BusinessManagement:
    def __init__(self):
        self.products = {}

    def add_product(self):
        pid = input("Enter Product ID: ")
        name = input("Enter Product Name: ")
        price = float(input("Enter Price: "))
        quantity = int(input("Enter Quantity: "))

        self.products[pid] = {
            "Name": name,
            "Price": price,
            "Quantity": quantity
        }

        print("\n✅ Product Added Successfully!\n")

    def view_products(self):
        if not self.products:
            print("\nNo Products Available.\n")
            return

        print("\n------ PRODUCT LIST ------")
        print("{:<10} {:<20} {:<10} {:<10}".format(
            "ID", "Name", "Price", "Qty"))

        for pid, details in self.products.items():
            print("{:<10} {:<20} {:<10} {:<10}".format(
                pid,
                details["Name"],
                details["Price"],
                details["Quantity"]
            ))

    def search_product(self):
        pid = input("Enter Product ID: ")

        if pid in self.products:
            print("\nProduct Found")
            print(self.products[pid])
        else:
            print("❌ Product Not Found")

    def delete_product(self):
        pid = input("Enter Product ID: ")

        if pid in self.products:
            del self.products[pid]
            print("✅ Product Deleted Successfully")
        else:
            print("❌ Product Not Found")

    def update_product(self):
        pid = input("Enter Product ID: ")

        if pid in self.products:
            price = float(input("Enter New Price: "))
            qty = int(input("Enter New Quantity: "))

            self.products[pid]["Price"] = price
            self.products[pid]["Quantity"] = qty

            print("✅ Product Updated Successfully")
        else:
            print("❌ Product Not Found")


system = BusinessManagement()

while True:

    print("\n====== BUSINESS MANAGEMENT SYSTEM ======")
    print("1. Add Product")
    print("2. View Products")
    print("3. Search Product")
    print("4. Update Product")
    print("5. Delete Product")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        system.add_product()

    elif choice == "2":
        system.view_products()

    elif choice == "3":
        system.search_product()

    elif choice == "4":
        system.update_product()

    elif choice == "5":
        system.delete_product()

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid Choice")