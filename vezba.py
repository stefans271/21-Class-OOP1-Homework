
from Product import Product
from ShoppingCart import ShoppingCart

iPhone16 = Product("iPhone16", 1500,500,"IOS") #definisemo objekte
samsung23Pro = Product("samsung 23Pro", 1200,200,"Android")
samsungA55g = Product("samsung A55", 500,5,"Android") #sa atributima

phoneCart=ShoppingCart() #metoda za objekte
phoneCart.add_product(iPhone16) #dodajemo objekte u korpu
phoneCart.add_product(iPhone16)
phoneCart.add_product(samsung23Pro)
phoneCart.add_product(samsungA55g)
phoneCart.add_product(samsungA55g)

phoneCart.show_products() #prikazujemo objekte iz korpe sa atributima iz metode
                          # show_products u klasi ShoppingCart
print(Product.number_of_types) #prikazi vrednosti kolicina dodatih IOS i Android tipova uredjaja



