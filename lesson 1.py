# Understanding Basics of Python

product_name1 = (input("Enter your Product One: "))
product_price1 = float(input("Enter your Product Price: "))

product_name2 = (input("Enter your Product two: "))
product_price2 = float(input("Enter your Product Price: "))

product_name3 = (input("Enter your Product Three: "))
product_price3 = float(input("Enter your Product Price: "))

print("\n===== RECEIPT =====")

print(f"1.{product_name1:<15} Rs. {product_price1:>15.2f}")
print(f"2.{product_name2:<15} Rs. {product_price2:>15.2f}")
print(f"3.{product_name3:<15} Rs. {product_price3:>15.2f}")

print("--------------------------")

subtotal = product_price1 + product_price2 + product_price3
print(f"{'Subtotal:':<15} Rs. {subtotal:>15.2f}")

tax = subtotal * (12 / 100)
print(f"{'Tax (12%):':<15} Rs. {tax:>15.2f}")

total = subtotal + tax
print(f"{'Total:':<15} Rs. {total:>15.2f}")

print("===========================")


