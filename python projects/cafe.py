menu={
    'Pizza': 250,
    'Pasta': 280,
    'Burger': 120,
    'Lasagna':400,
    'Sandwich':180,
    'Coffee':150,
    'Shake': 200,

}
print("Welcome To Aashka's Restraunt :)")
print("Pizza: 250 Rs.\nPasta: 280 Rs.\nBurger: 120 Rs.\nLasagna: 400 RS.\nSandwich: 180Rs.\nCoffee: 150 Rs.\nShake: 200 Rs.")
order_total=0
item= input("What do u want to order?:")
if item in menu:
    order_total+=menu[item]
    print(f"{item} has been added to your order")
else:
    print(f"Ordered {item} is not available in our restaurant")
    
another_order = input("Do you want anything else?(yes/no)")
if another_order=="yes":
    item_2=input("plz order:")  
    if item_2 in menu:
       order_total+=menu[item_2] 
       print(f"{item_2} has been ordered")
    else:
       print(f"{item_2} is not available!")


print(f"Your total amount to pay :{order_total}")       