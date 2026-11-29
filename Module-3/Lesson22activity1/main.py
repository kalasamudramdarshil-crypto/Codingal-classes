basket1 = {"apple", "banana", "mango", "apple", "pineapple"}
basket2 = {"mango", "kiwi", "banana", "kiwi"}
print("Basket 1:", basket1)
print("Basket 2:", basket2)

basket1.add("orange")
print("Basket 1 after adding orange:", basket1)

common_fruits = basket1.intersection(basket2)
print("common fruits are :",common_fruits)

import array as arr
fruit_counts = arr.array('i',[3,5,2,4])
print("Fruit counts array:", fruit_counts)       

