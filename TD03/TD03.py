

 #Un programme qui calcule la racine carrée d'un nombre entré au clavier
#Attention: le programme plante si le nombre entré est négatif

import math

print(" **** Bienvenue ! **** ")
x = int(input(" Entrez un nombre positif : "))
print("La racine carrée de",x,"vaut", math.sqrt(x))

# La suite est une série d'exercices afin de mettre en application mes connaissances
# y'a un monde ou je sépare chaque exo en fichier .py différents .

# 1. Minimum et Maximum.
print("Le minimum et le maximum")

x = int(input("Entrez le premier entier: "))
y = int(input("Entrez le second entier: "))
z = int(input("Entrez le troisiemme entier: "))

print("Le max des 3 entieres est:", max(x,y,z),", " "Le minimum est:", min(x,y,z),)


# 2. Le plus grand commun diviseur.
import math
print("Le plus grand commun diviseur.")

x = int(input("Entrez le premier nombre entier: "))
y = int(input("Entrez le second nombre entier: "))

print("Le plus grand commun diviseur est de ", math.gcd(x,y))


# 3. Tirer un nombre au hasard. 
import random
print("Trier un nombre au hasard.")

n = int(input("Entrez le premier nombre entier: "))
m = int(input("Entrez le second nombre entier: "))

print(random.randint(n,m))


# 4. Secondes en minutes.
print("Secondes en minutes.")

x = int(input("Entrez le nombre total de secondes:"))

minutes = x//60
reste = x % 60
print(minutes, "minutes", reste, "secondes")


# 5. Trier des nombres. 
print("Trier des nombres")

x = int(input("Entrez le premier entier: "))
y = int(input("Entrez le second entier: "))
z = int(input("Entrez le troisiemme entier: "))

liste = [x,y,z]
print(sorted(liste))


# 6. Les intérêts sur une année.

x = int(input("Entrez le montant placé en euros: " ))

print("Les intérêts après un an seront de:", (x*2)/100, "euros")

# 7. Les intérêts sur plusieurs années.

x = int(input("Entrez le montant placé en euros: "))
a = int(input("Entrez la durée du placement en années: "))

total = ((x*2)/100) * a

print("Les intérêts reçus après", a, "année(s), seront de:", total)
