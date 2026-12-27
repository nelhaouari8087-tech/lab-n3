from typing import List, Tuple

REMISE_ETUDIANT: float = 0.10
REMISE_FIDELITE: float = 0.15
ANCIENNETE_REQUISE: int = 5
PALIER_PRIME: float = 100
MONTANT_PRIME: float = 5.0
LARGEUR: int = 34

Ligne = Tuple[str, float]


def lister_remises(tarif: float, est_etudiant: bool,
                   anciennete: int) -> List[Ligne]:
    regles = (
        (est_etudiant, "Étudiant (10 %)", tarif * REMISE_ETUDIANT),
        (anciennete >= ANCIENNETE_REQUISE, "Fidélité (15 %)",
         tarif * REMISE_FIDELITE),
        (tarif > PALIER_PRIME, "Bonus plus de 100 €", MONTANT_PRIME),
    )
    return [(nom, somme) for applicable, nom, somme in regles if applicable]


def calculer_total(tarif: float, est_etudiant: bool,
                   anciennete: int) -> Tuple[float, float]:
    remises = lister_remises(tarif, est_etudiant, anciennete)
    total = sum(somme for _, somme in remises)
    a_payer = max(tarif - total, 0.0)
    return total, a_payer


def formater_ligne(nom: str, somme: float) -> str:
    return f"{nom:<22}{somme:>10.2f} €"


def imprimer_recu(tarif: float, est_etudiant: bool, anciennete: int) -> None:
    total, a_payer = calculer_total(tarif, est_etudiant, anciennete)
    separateur = "-" * LARGEUR

    recu = [separateur, formater_ligne("Prix initial", tarif)]
    for nom, somme in lister_remises(tarif, est_etudiant, anciennete):
        recu.append(formater_ligne(nom, -somme))
    recu.append(separateur)
    recu.append(formater_ligne("Réduction totale", total))
    recu.append(formater_ligne("PRIX FINAL", a_payer))

    print("\n".join(recu))


def main() -> None:
    print("=== Calcul de réduction ===")
    try:
        saisie = input("Prix du produit (€) : ")
        tarif = float(saisie.strip().replace(",", "."))
        reponse = input("Êtes-vous étudiant ? (o/n) ")
        est_etudiant = reponse.strip().lower() == "o"
        anciennete = int(input("Fidélité (en années) : "))
    except ValueError:
        print("Saisie invalide, merci d'entrer un nombre.")
    else:
        if tarif <= 0 or anciennete < 0:
            print("Le prix doit être positif et la fidélité "
                  "ne peut pas être négative.")
        else:
            imprimer_recu(tarif, est_etudiant, anciennete)


if __name__ == "__main__":
    main()
