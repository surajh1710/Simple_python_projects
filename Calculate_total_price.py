available_items = [
    {"1": "computer", "price": 10.0,"Quantity": 2},
    {"2": "monitor", "price": 15.0,"Quantity": 10},
    {"3": "keyboard", "price": 20.0,"Quantity": 8},
    {"4": "mouse", "price": 5.0,"Quantity": 5},
    {"5": "printer", "price": 25.0,"Quantity": 6},
    {"6": "scanner", "price": 30.0,"Quantity": 4}
]
print("Please add options from the list below:")
for i in available_items:
    first_key=list((i.keys()))[0]
    print(f"{first_key}: {i[first_key]}")
print("0: to finish")
current_input= None
total_price=0
while current_input != "0":
    
    for i in available_items:
        first_key = list(i.keys())[0]
        if current_input == first_key:
            if i['Quantity']==0:
                print(f"{i[first_key]} is out of stock")
            else:
                total_price = total_price+i['price']
                i['Quantity']-=1
    current_input = input("Please enter the item number: ")
    print("Item added to cart")
print("Your total price is: $", total_price)



