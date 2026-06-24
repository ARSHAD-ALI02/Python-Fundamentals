# Understanding Classes and Objects

class Product:

    def __init__(self,name,price):
        self.name = name
        self.price = price
    
    def apply_discount(self,percent):                   
        return self.price * (1 - percent/100)
    
    def __str__(self):
        return f"{self.name:<15} Rs.{self.price:>8.2f}"
    
p1 = Product("Coffee", 350)
p2 = Product("Juice", 650)

print(p1)
print(p2.apply_discount(10))
print(p1.name)
