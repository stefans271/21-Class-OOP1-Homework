#Klasa = npr.Osoba
#Atributi(varijable) = ime,visina,tezina...
#Osoba=>ime,visina,tezina...
#Objekat->Tomislav,180,100...

#Objekat:
#npr.class Product=>name,price,amount...(ovo je klasa)
    #class Product->"hleb", 123, 1...(ovo je objekat)

#Ispravno pozivanje i pisanje klase:
class PersonAll:

    def __init__(self,name,age):
        self.name = name
        self.age = age

    def write_my_name(self):
        print(self.name,self.age)

#Ispravno pisanje Objekta:
toma=PersonAll("Toma",20)
toma.write_my_name()
marko=PersonAll("Marko",32)
marko.write_my_name()



