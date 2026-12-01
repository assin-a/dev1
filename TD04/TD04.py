
# Illustration de l'utilisation de l'instruction "if":
x = int(input("Entrez un nombre entier: "))
if x>0:
    print("Ce nombre est positif")
elif x<0:
    print("Ce nombre est négatif")
else:
    print("Le nombre vaut 0")


# ":" Annonce le début d'un bloc de code, un nouveau bloc de code doit obligatoirement
# Commencer au moins 1 espace après le précédent, préférablement 4 espaces.



# 1. L'âge "if".

x = int(input("Entrez votre âge: "))
if x<18:
    print("Vous êtes mineur.")
else:
    print("Vous êtes majeur.")


# 2. Le maximum.
x = int(input("Entrez un premier nombre: "))
y = int(input("Entrez un second nombre: "))

if x<y:
    print("Le maximum est de:", y,)
else:
    print("Le maximum est de:", x,)


# 3. Paire ou impaire - if/else.
x = int(input("Entrez un nombre: "))
if x % 2 == 0:
    print("Ce nombre est pair.")
else:
    print("Ce nombre est impair.")


# 4. Les espaces if-elif-else.

x = input("Entrez du texte: ")
espaces = x.count(" ")
if espaces == 1:
    print("Votre texte contient un unique espace. ")
elif espaces > 1:
    print("Votre texte contient plus d'un espace.")
else:
    print("Votre texte ne contient pas d'espace.")