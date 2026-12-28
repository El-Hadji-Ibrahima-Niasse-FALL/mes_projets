<<<<<<< HEAD
import random

secret = random.randint(1, 20)
essais = 0
reponse = 0

print("J'ai choisi un nombre entre 1 et 20.")

while reponse != secret:
    reponse = int(input("Ton essai : "))
    essais = essais + 1

    if reponse < secret:
        print("C'est plus grand !")
    elif reponse > secret:
        print("C'est plus petit !")

print("Bravo ! Trouvé en", essais, "essais.")
=======

>>>>>>> 93e83dffb392ba19d13c0aa7a178076f24d64ada
