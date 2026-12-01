
# # Illustration de l'utilisation de l'instruction "if":
# x = int(input("Entrez un nombre entier: "))
# if x>0:
#     print("Ce nombre est positif")
# elif x<0:
#     print("Ce nombre est négatif")
# else:
#     print("Le nombre vaut 0")


# # ":" Annonce le début d'un bloc de code, un nouveau bloc de code doit obligatoirement
# # Commencer au moins 1 espace après le précédent, préférablement 4 espaces.



# # 1. L'âge "if".

# x = int(input("Entrez votre âge: "))
# if x<18:
#     print("Vous êtes mineur.")
# else:
#     print("Vous êtes majeur.")


# # 2. Le maximum.
# x = int(input("Entrez un premier nombre: "))
# y = int(input("Entrez un second nombre: "))

# if x<y:
#     print("Le maximum est de:", y,)
# else:
#     print("Le maximum est de:", x,)


# # 3. Paire ou impaire - if/else.
# x = int(input("Entrez un nombre: "))
# if x % 2 == 0:
#     print("Ce nombre est pair.")
# else:
#     print("Ce nombre est impair.")


# # 4. Les espaces if-elif-else.

# x = input("Entrez du texte: ")
# espaces = x.count(" ")
# if espaces == 1:
#     print("Votre texte contient un unique espace. ")
# elif espaces > 1:
#     print("Votre texte contient plus d'un espace.")
# else:
#     print("Votre texte ne contient pas d'espace.")


# # 5. Les voyelles.
# x = input("Entrez un mot: ")
# voyelles = ["a","e","i","o","u","y"]
# if x[0].lower() in voyelles:
#     print("La première lettre de votre mot est une voyelle. ")
# else:
#     print("La première lettre de votre mot n'est pas une voyelle. ")


# # 6. première == dernière ?

# x = input("Entrez un mot: ")

# if x[0] == x[len(x)-1]:
#     print("La première et la dernière lettre sont identiques. ")
# else:
#     print("La première et la dernière lettre sont différentes. ")


# # 7. Le type de triangle. 
# coté_1 = float(input("Entrez la longueur du premier côté du triangle: ")) 
# coté_2 = float(input("Entrez la longueur du second côté du triangle: "))
# coté_3 = float(input("Entrez la lonugeur du troisieme côté du triangle: "))

# if coté_1 == coté_2 and coté_1 == coté_3:
#     print("Le triangle est équilatéral. ")
# elif coté_1 == coté_2 or coté_2 == coté_3 or coté_1 == coté_3: 
#     print("Le triangle est isocèle. ")
# else:
#     print("Le triangle est quelconque. ")


# # 8. Égalité de fractions. 
# a = float(input("Entrez le premier nombre: "))
# b = float(input("Entrez le second nombre: "))
# c = float(input("Entrez le troisieme nombre: "))
# d = float(input("Entrez le quatrieme nombre: "))

# if  b == 0 or d == 0: 
#     print("Erreur, la division par 0 n'est pas possible ")
# elif a/b == c/d: 
#     print("True")
# else:
#     print("Les fractions ne sont pas égales. ")

# 9. Droites./