print("Welcome to Inventory List Analyzer!")
items = []
while True:
    
    new_name = input("Enter item name :")
    new_category = input("Enter category :")
    new_quantity = int(input("Enter quantity:"))

    new_item = {
    "name":new_name,
    "category":new_category,
    "quantity":new_quantity
    }

    items.append(new_item)

    p = input("Do you want to add more items? (Y/N):")

    if p.lower()!= "y":
        break

print("======= INVENTORY SUMMARY =======")

total_item =len(items)

print("Total Different Items:",total_item)

#display item names:
names = []
for i in items:
    names.append(i["name"])

print("Explanation: You entered",total_item,"different items.")

#calculate total quantity:
total_quantity = 0

for i in items:
    total_quantity = total_quantity + i["quantity"]
print("\nTotal Quantity in Stock:", total_quantity)
print("Explanation: Sum of all quantities:", end=" ")

for i in range(len(items)):
    print(items[i]["quantity"], end="")

    if i != len(items) - 1:
        print(" + ", end=" ")
print(" =",total_quantity)

#calculate average quantity:
average = total_quantity / total_item
print("\n\nAverage Quantity of per item:",average)

print(f"Explanation: Average = {total_quantity} total / {total_item} items")

#find the most stocked items:
most_stocked = max(items, key=lambda x: x["quantity"])
print("\nMost Stocked Item:",most_stocked["name"],"(", most_stocked["quantity"],"units)")

print("Explanation:",most_stocked["name"],"has the highest quantity among all items.")

#find least stocked items:
least_stocked = min(items, key=lambda x: x["quantity"])

print("\nLeast Stocked Item:", least_stocked["name"], "(", least_stocked["quantity"], "units.)")

print("Explanation:", least_stocked["name"],"has the lowest quantity.")

print("\n----------------------------------------")

# find unique categories:
categories = set()

for i in items:
    categories.add(i["category"].lower())

print("\nUnique Categories in Inventory:",categories)

print("Explanation: Categories are taken from user input and converted to lowercase.")
print("No duplicates are shown here.")

print("\n----------------------------------------")

#sort items by quantity(descending):
sorted_items = sorted(items, key=lambda x: x["quantity"], reverse=True)
print("\nItems Sorted by Quantity (High to Low):\n")

for i in range(len(sorted_items)):
    print(i + 1, ".", sorted_items[i]["name"], "-",sorted_items[i]["quantity"], "units")

print("\nExplanation: Items are sorted using the quantity feild from highest to lowest.")

print("\n----------------------------------------")

#sort categories alphabetically:
sorted_categories = sorted(categories)
print("\nCategories in Alphabetical Order:\n")
for i in range(len(sorted_categories)):
    print(i + 1,".", sorted_categories[i])

print("\nExplanation: The set of unique categories was sorted alphabetically for display.")

print("\n========== END OF REPORT ==========")