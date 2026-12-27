gauche, droite = 15, 4

resultats = {
    "+": gauche + droite,
    "-": gauche - droite,
    "*": gauche * droite,
    "/": gauche / droite,
    "//": gauche // droite,
    "%": gauche % droite,
    "**": gauche ** droite,
}
for symbole, valeur in resultats.items():
    print(f"{gauche} {symbole} {droite} = {valeur}")

puissance = 2 ** 3 ** 2
print(f"2 ** 3 ** 2 = {puissance}")

premier, second = 20, 15
comparaisons = [
    premier == second,
    premier != second,
    premier < second,
    premier > second,
    premier <= second,
    premier >= second,
]
for comparaison in comparaisons:
    print(comparaison)

print("abc" < "abd")

somme = 0.1 + 0.2
ecart = abs(somme - 0.3)
print(somme == 0.3)
print(ecart < 1e-9)

annees = 22
a_le_permis = True
sans_antecedent = False

est_majeur = annees >= 18
conduite_autorisee = est_majeur and a_le_permis
print(f"Peut conduire : {conduite_autorisee}")

location_autorisee = annees >= 21 or (a_le_permis and sans_antecedent)
print(f"Peut louer une voiture : {location_autorisee}")

print(f"Sanction : {not sans_antecedent}")
