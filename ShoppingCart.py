#napravi klasu ShoppingCart
#dodaj metodu add_product, koja sluzi za punjenje korpe

class ShoppingCart:

    def __init__(self):
        self.items=[]

    def add_product(self, item): #dodajemo item u items-atribut objekta
        self.items.append(item)

    def show_products(self): #za prikaz imena,cena svih proizvoda(items) iz korpe
        for item in self.items:
            print(item.name, item.price)



