menu ={
    'Pizza':40,
    'Pasta':60,
    'Burger':80,
    'Maggi':50,
    'Coffee':70,
    'Cold drink':50,
    'Chicken 65':150,
}
#Greet
print("Welcome to Python Restaurant")

print("Pizza: Rs 40\nPasta: Rs 60\nBurger: Rs 80\nMaggi: Rs 50\nCoffee: Rs 70\nCold drink: Rs 50\nChicken 65: Rs 150")

order_total = 0

#50+70=120

item_1 =input("Enter The name of item you want to order = ")

if item_1 in menu:
    order_total += menu[ item_1] #0+50
    print(f"Your item {item_1} has been added to your order")

else:
    print(f"Ordered item {item_1} is not avaialable yet!")

another_order = input("Do you want to add another item? (Yes/No): ")    

if another_order =="Yes":

    item_2 = input("Enter the name of second item = ")

    if item_2 in menu:
        order_total += menu[item_2]
        print(f"item {item_2} has been added to order ")

    else:
        print(f"Ordered item {item_2} is not avaialable!")

another_order = input("Do you want to add another item? (Yes/No): ")    

if another_order =="Yes":

    item_3 = input("Enter the name of Third item :")

    if item_3 in menu:
        order_total += menu[item_3]
        print(f"item {item_3} has been added to order ")

    else:
        print(f"Ordered item {item_3} is not avaialable!")

another_order =input("Do you want to add another iteam?..(Yes/No): ")

if(another_order=="Yes"):

    item_4=input("Enter the name of fourth item :")

    if item_4 in menu:

        order_total+= menu[item_4]
        print(f"Item {item_4} has been added eo order ")
    else:

        print(f"Order item {item_4} is not available")

print(f"The total amount of item to pay is {order_total} Rupee ")

print("Which method, whould you like to pay ?")

print("1. Online (UPI)\n2. Cash\n3. Card")

choice=int(input("Inter your choice (1 t0 3): "))

if choice==1:

    print("Thank you for selecting the UPI Here is the UPI number (+91-9161564246) or UPI Qr code")

elif choice==2:

    print("Thanks for your respond my waiter callect the cash as sooon as possible")

elif choice==3:

    print("Thanks for your respond my waiter callect the card as sooon as possible ")

else:
    print("please enter valid number")
    
print("Thanks for visiting in my Resturant .")