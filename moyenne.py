prenom = input("Ton prénom : ")
note1 = float(input("Première note : "))
note2 = float(input("Deuxième note : "))

moyenne = (note1 + note2) / 2
print(prenom, "ta moyenne est", moyenne)

if moyenne >= 10:
    print("Félicitations, tu as réussi !")
else:
    print("Courage, tu vas y arriver !")