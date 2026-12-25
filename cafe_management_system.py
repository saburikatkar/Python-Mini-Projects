menu={
    "pizza":120,
    "burger":70,
    "pasta":130,
    "cold coffee":60,
    "hot chocolate":40,
    "fries":90,
    
}

print("welcome to PYTHON Restaurant")
for item,price in menu.items():
    print(f"{item}: Rs {price}")    

ordered_total=0
item_1=input("Enter the name of item you want to order : ")
if item_1 in menu:
  ordered_total +=menu[item_1]  
  print(f"your item {item_1} has been added to your order")
else:
    print(f"your ordered item {item_1} is not available,please order from the menu")  


another_order = input("Do you want to add another item ? (yes/no)")
if another_order=="yes":

     item_2=input("Enter the name of second item you want to order : ")
     if item_2 in menu:
        ordered_total +=menu[item_2]  
        print(f"your item {item_2} has been added to your order")
     else:
       print(f"your ordered item {item_2} is not available,please order from the menu")  
    
    
print(f"The total amount of items to pay is {ordered_total} Rs")    
