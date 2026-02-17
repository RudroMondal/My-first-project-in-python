menu = {
'Pizza':50,
'Pasta':70,
'Dal Makni':90,
'Salad':40,
'Dal Vat':100,
'Sabji':80,
}

print("Wellcome to our Restaurant")
print("Pizza: Tk50\nPasta: Tk70\nDal Makni: Tk90\nSalad: Tk40\nDal Vat: Tk100\nSabji: Tk80")

order_total=0

item_1=input("Your order Please :")
if item_1 in menu:
    order_total += menu[item_1]
    print(f"Your item {item_1} is added to your Order")

else:
    print(f"Ordered item {item_1} is not avaialable yet!")

another_order = input("Do you want to add another item ? (Yes/No)")

if another_order == "Yes":
    item_2=input("Your second order name Please :")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"Your second order {item_2} is added to your Order")
    else:
        print(f"Ordered item {item_2} is not avaialable !")

print(f"The total amount of item to pay is {order_total}Tk")






