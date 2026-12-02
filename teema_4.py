from random import *
ostud=["piim", "sai", "leib", "juust", "vorst"]
hinnad=[] # tühja listi loomine
for i in range(len(ostud)):
    hind=round(uniform(0.5, 3), 2)
    hinnad.append(hind) # hindade lisamine listi
print("Tere tulemast poodi!")
print("Meil on järgmised tooted:", ostud)
print("Hinnad on järgmised:", hinnad)
#kuvame ekraanile toode-hind
for i in range(len(ostud)): # i=0,1,2,3,4
    print(f"{ostud[i]} - {hinnad[i]} €")
arve=[]
for ost in ostud:
    vastus=input(f"Kas soovite osta {ost}? (jah/ei): ")
    if vastus.lower()=="jah":
        while True:
            kogus=input(f"Kui palju {ost} soovite osta? ")
            if kogus.isdigit():
                kogus=int(kogus)
                hind=hinnad[ostud.index(ost)]
                summa=kogus*hind
                arve.append((ost, kogus, hind, summa))
                break
            else:
                print("Sisestatud kogus ei ole korrektne:")
    elif vastus.lower()=="ei":
         continue
    else:
         print("Palun vastake 'jah' või 'ei'.") #laske kasutaja uuesti sisestada

print("\nTšekk:")
kokku=0
for toode, kogus, hind, summa in arve:
    print(f"{toode}: {kogus} x {hind} € = {summa} €")
    kokku+=summa
print("__________________________")
print(f"Kokku: {kokku} €")