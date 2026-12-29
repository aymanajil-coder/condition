prix = float(input("entre votre prix :"))

if prix<0:
    print("error de prix ")
else :
    heure=int(input("entre votre heure :"))
    if heure<0 or heure>23 :
        print("error de heure")
    else:
        if heure>=20 or heure<=6 :
            print("Prix au compteur :",prix)
            print("Heure (0 à 23) :",heure)
            prix =prix *1.50
            print(f"A payer:{prix:.2f} DH")
        else :
            print("Prix au compteur :",prix)
            print("Heure (0 à 23) :",heure)
            print(f"A payer:{prix:.2f} DH")
    