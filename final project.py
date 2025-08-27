class BoosttvGroceryList:

    def __init__(self, items=None):

        # If items are given, use them. Otherwise start empty.

        if items is None:

            self.items = []

        else:

            self.items = items



    def __str__(self):

        # Display the grocery list with each item and total cost

        result = "Grocery List:\n"

        total = 0

        for item in self.items:

            line = f"- {item['item'].capitalize()}: {item['quantity']} @ ${item['price']:.2f} each"

            result += line + "\n"

            total += item['quantity'] * item['price']

        result += f"Total Cost: ${total:.2f}"

        return result



    def add_item(self, item, quantity, price):

        for entry in self.items:

            if entry['item'].lower() == item.lower():

                entry['quantity'] += quantity

                entry['price'] = price

                print(f"Updated {item} with new quantity {entry['quantity']} and price ${price:.2f}")

                return True

        self.items.append({"item": item.lower(), "quantity": quantity, "price": price})

        print(f"Added {item} to the list.")

        return True



    def remove_item(self, item):

        for i, entry in enumerate(self.items):

            if entry['item'].lower() == item.lower():

                self.items.pop(i)

                print(f"Removed {item} from the list.")

                return True

        print(f"Error: {item} not found.")

        return False



    def update_price(self, item, price):

        for entry in self.items:

            if entry['item'].lower() == item.lower():

                entry['price'] = price

                print(f"Updated price of {item} to ${price:.2f}")

                return True

        print(f"Error: {item} not found.")

        return False



    def update_quantity(self, item, quantity):

        for entry in self.items:

            if entry['item'].lower() == item.lower():

                entry['quantity'] = quantity

                print(f"Updated quantity of {item} to {quantity}")

                return True

        print(f"Error: {item} not found.")

        return False



    def get_list(self):

        return self.items



    def get_total_cost(self):

        total = 0

        for item in self.items:

            total += item['quantity'] * item['price']

        return total





# === Using the GroceryList class ===



# Provided groceries list

groceries = [

    {"item": "apples", "quantity": 5, "price": 1.50},

    {"item": "bananas", "quantity": 2, "price": 0.75},

    {"item": "oranges", "quantity": 3, "price": 0.99},

    {"item": "milk", "quantity": 1, "price": 2.50},

    {"item": "bread", "quantity": 2, "price": 1.25},

    {"item": "eggs", "quantity": 6, "price": 1.99}

]



# Step 1: Instantiate the GroceryList with the provided groceries

my_list = GroceryList(groceries)



# Step 2: Print the initial list and total

print("Initial Grocery List:")

print(my_list, "\n")



# Step 3: Add 1 unit of cheese at $3.49

my_list.add_item("cheese", 1, 3.49)

print(my_list, "\n")



# Step 4: Remove all bananas

my_list.remove_item("bananas")

print(my_list, "\n")



# Step 5: Update the quantity of apples to 8

my_list.update_quantity("apples", 8)

print(my_list, "\n")



# Step 6: Update eggs price to $2.09

my_list.update_price("eggs", 2.09)

print(my_list, "\n")



# Step 7: Print the final list and total

print("Final Grocery List:")

print(my_list)