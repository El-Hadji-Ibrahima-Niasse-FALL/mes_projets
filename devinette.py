import random

secret = random.randint(1, 100)
essais = 0
reponse = 0

print("J'ai choisi un nombre entre 1 et 100.")

while reponse != secret:
    reponse = int(input("Ton essai : "))
    essais = essais + 1

    if reponse < secret:
        print("C'est plus grand !")
    elif reponse > secret:
        print("C'est plus petit !")

print("Bravo ! Trouvé en", essais, "essais.")