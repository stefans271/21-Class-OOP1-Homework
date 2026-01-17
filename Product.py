class Product:
#name,price,amount,type(food,technology...)
    number_of_products=0 #ovo je klasni atribut
    allowed_types=["IOS","Android"]
    number_of_types= {"Android":0,"IOS":0} #biblioteka za dodavanje types sa Amount

    def __init__(self,name,price,amount,type):
        #mozemo preko IF uslova ispisati sami resenje neke greske:
        if amount<1:
            raise ValueError("Amount must be greater than 0") #definicija greske RAISE ERROR
        if type not in Product.allowed_types:
            raise ValueError("Type of product must be IOS or Android")
        #if not type=="IOS" and not type=="Android":
            #raise ValueError("Type of product must be IOS or Android")
        self.name=name
        self.price=price
        self.amount=amount
        self.type=type
        Product.number_of_products+=1 #uvek ide ime klase.atribut se pise posle
        Product.number_of_types[type]+=amount #ovo je isto kao da smo dodali "IOS 5 komada"
                                              #Product.number_of_types["IOS"]+=5


#za domaci: proveriti types za dodavanje proizvoda u korpu: dozvoljeno samo android i IOS;
#ako nisu ti tipovi, izbaciti gresku sa Raise valueError
#definisati nacin za pracenje kolicine (Amount) dodatih IOS i Android uredjaja u korpi,
# npr.u klasi Product imamo 60 IOS uredjaja





