# Store all items
items = []

# Add a new item
def add_item():
  print("\n--- Add New Item ---")
  item_code = input("Enter Item Code: ")

  # Check for duplicate code
  for item in items:
    if item["code"] == item_code:
      print("Item code already exists!")
      return

  item_name = input("Enter Item Name: ")
  unit_price = float(input("Enter Unit Price: "))
  quantity = int(input("Enter Quantity: "))

  # Validate price and quantity
  if unit_price <= 0 or quantity < 0:
    print("Invalid price or quantity!")
    return

  new_item = {
    "code": item_code,
    "name": item_name,
    "price": unit_price,
    "quantity": quantity
  }

  items.append(new_item)
  print("Item added successfully!")


# View all items
def view_items():
  print("\n--- Available Items ---")

  if len(items) == 0:
    print("No items available.")
  else:
    for item in items:
      print("\nItem Code:", item["code"])
      print("Item Name:", item["name"])
      print("Unit Price: Rs.", item["price"])
      print("Quantity:", item["quantity"])


# Search item by code
def search_item():
  print("\n--- Search Item ---")
  code = input("Enter Item Code: ")

  for item in items:
    if item["code"] == code:
      print("\nItem Found!")
      print("Item Name:", item["name"])
      print("Unit Price: Rs.", item["price"])
      print("Quantity:", item["quantity"])
      return item

  print("Item not found!")
  return None


# Calculate total bill
def calculate_bill(price, quantity):
  bill = price * quantity
  return bill


# Sell an item
def sell_item():
  print("\n--- Sell Item ---")
  code = input("Enter Item Code: ")

  for item in items:
    if item["code"] == code:
      quantity = int(input("Enter Quantity to Sell: "))

      if quantity <= 0:
        print("Enter a valid quantity!")
        return

      # Check stock availability
      if quantity <= item["quantity"]:
        bill = calculate_bill(item["price"], quantity)
        item["quantity"] = item["quantity"] - quantity

        print("\n--- Sales Bill ---")
        print("Item Name:", item["name"])
        print("Unit Price: Rs.", item["price"])
        print("Quantity Sold:", quantity)
        print("Total Bill: Rs.", bill)
        print("Sale completed successfully!")
      else:
        print("Not enough stock available!")

      return

  print("Item not found!")


# Restock an item
def restock_item():
  print("\n--- Restock Item ---")
  code = input("Enter Item Code: ")

  for item in items:
    if item["code"] == code:
      quantity = int(input("Enter Quantity to Add: "))

      if quantity <= 0:
        print("Enter a valid quantity!")
        return

      item["quantity"] = item["quantity"] + quantity
      print("Stock updated successfully!")
      print("New Quantity:", item["quantity"])
      return

  print("Item not found!")


# Show low stock items
def show_low_stock():
  print("\n--- Low Stock Items ---")
  found = False

  for item in items:
    if item["quantity"] < 5:
      print("\nItem Code:", item["code"])
      print("Item Name:", item["name"])
      print("Quantity:", item["quantity"])
      found = True

  if found == False:
    print("No low stock items!")


# Main menu loop
while True:
  print("\n==============================")
  print(" SHOP INVENTORY MANAGEMENT")
  print("==============================")
  print("1. Add Item")
  print("2. View Items")
  print("3. Search Item")
  print("4. Sell Item")
  print("5. Restock Item")
  print("6. Show Low Stock Items")
  print("7. Exit")

  choice = input("\nEnter Your Choice: ")

  if choice == "1":
    add_item()
  elif choice == "2":
    view_items()
  elif choice == "3":
    search_item()
  elif choice == "4":
    sell_item()
  elif choice == "5":
    restock_item()
  elif choice == "6":
    show_low_stock()
  elif choice == "7":
    print("Thank you for using the system!")
    break
  else:
    print("Invalid choice! Please try again.")