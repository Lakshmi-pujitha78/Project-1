class Product:
    def __init__(self,name,price):
        self.name=name
        self.price=price
class ShoppingCart:
    def __init__(self):
        self.items=[]
    def add_item(self,Product):  
        self.items.append(Product)  
    def remove_item(self,name):
        self.items=[item for item in self.items if item.name!=name] 
    def View_cart(self):
        if not self.items:
            print("Cart is empty.")
        else:
            for i,item in enumerate(self.items,1):
                print(f"(i).{item.name}.${item.price}")
    def total(self):
        return sum(item.price for item in self.items) 
def main():
    cart=ShoppingCart()
    Products=[
    Product("Shoes",50),
    Product("T-Shirt",20),
    Product("Watch",130),
    Product("Cap",10)     
    ]
    while True:
        print("\n==Shopping Menu===")
        print("1.View Products")
        print("2.Add to Cart")
        print("3.Remove from Cart")
        print("4.View Cart")
        print("5.Chekout")
        print("6.Exit")
        choice=input("Select option:")
        if choice=="1":
            for i,p in enumerate(Products,1):
                print(f"{i}.{p.name}-${p.price}")
        elif choice=="2":
            p_id=int(input("Enter product number:"))-1
            if 0 <=p_id<len(Products):
                cart.add_item(Products[p_id])
                print("Added to cart.")
            else:
                print("Invalid product.")
        elif choice=="3":
            name=input("Enter product name to remove:") 
            cart.remove_item(name)
            print("Removed from cart.")
        elif choice=="4":
            cart.View_cart()
        elif choice=="5":
            cart.View_cart()
            print("Total:$",cart.total())
        elif choice=="6":
            print("Thanks for Shopping!")
            break  
        else:
            print("Invalid choice.") 
main()                                






                        