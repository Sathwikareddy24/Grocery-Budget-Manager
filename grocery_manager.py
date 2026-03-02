


grocery_list = []
item_prices = []

def show_receipt(names,prices):
  """Prints a formatted list of all items and their costs."""
  print("\n--- YOUR FINAL RECEIPT ---") 

  for i in range(len(names)):
    print(f"{i+1}.{names[i].capitalize()}: ${prices[i]:.2f}")

  print("-------------------------")
  print(f"Total Items: {len(name)}")

user_name = input("Please enter your name: ")
budget = float(input(f"Hello {user_name}, what is your total budget for today? $"))

print(f"\nWelcome {user_name}! Your starting budget is ${budget:.2f}.")

while True:
  item_input = input("\nEnter item name (or type 'done' to finish): ")
  item = item_input.lower().strip() 

  if item == "done":
    print("\nFinalizing your list..") 
    break 
  price_input = input(f"How much does {item} costs? ")
  price = float(price_input) 

  if price <= budget:
    grocery_list.append(item)
    item_prices.append(price)
    budget = budget - price 
    print(f"Added {item}! Remaning budget: ${budget:.2f}")
  else:
    print(f"Sorry, you only have ${budget:.2f} left.You can't afford that!")

  print(f"Remaning Change: ${budget:.2f}")
  print(f"Thank you for shopping!")
