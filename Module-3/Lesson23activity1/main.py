items = ("pencil","eraser","notebook","sharpener","glue")
stock_counts = [12,0,8,5,3]

inventory = {item: count for item, count in zip(items,stock_counts)}
print(inventory)

in_stock_items = [item for item in items if inventory[item] > 0]
print(in_stock_items)

chosen_item = input("Which item would you like to buy?")
if chosen_item not in inventory or inventory[chosen_item] == 0:
    print(chosen_item, "That item is out of stock")
    exit()
         
prices = [10,5,40,15,20]
markup = int(input("Enter the markup amount to add to every price:  "))

marked_up_prices = list(map(lambda p: p + markup, prices))
print("Marked up prices:", marked_up_prices)

print("Here is your receipt")  
