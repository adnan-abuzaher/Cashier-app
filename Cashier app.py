from numpy.ma.core import append

total_price_of_recepit=[]
while True:
    product_name=input("Enter the product name: ")
    if product_name == "exit" or len(product_name)==0:
        break

    product_price = float(input("Enter the product price: "))
    product_quan = float(input("Enter the quan of the products: "))
    product_t_price=product_price*product_quan
    total_price_of_recepit.append(product_t_price)
    print("*"*20)
    print(f"item name: {product_name}")
    print(f"No of items*Item Price: {product_quan}*{product_price}")
    print(f"total price {product_t_price}")
    print("*"*20)

a=sum(total_price_of_recepit)

print(f"TOTAL: {a}")
print("*"*20)
print("Thank you for shopping with us!")




