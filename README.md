# Lab 3 : opérations et logique

Ce dépôt montre comment utiliser les opérateurs arithmétiques, les comparaisons et la logique booléenne, puis les applique à un mini-projet de réduction.

## Contenu

- `lab3_operations.py` : calculs, comparaisons et conditions combinées.
- `mini_reduction.py` : calcule les remises et imprime un reçu.
- `test_reduction.py` : tests unitaires des règles.

## Lancement

Python 3.8 ou plus récent suffit.

```bash
python lab3_operations.py
python mini_reduction.py
```

## Règles métier

| Condition | Remise |
|---|---|
| Client étudiant | 10 % du prix initial |
| Au moins 5 ans de fidélité | 15 % du prix initial |
| Prix strictement supérieur à 100 € | 5 € |

```mermaid
flowchart TD
    A[Saisie du prix, du statut et de l'ancienneté] --> B{Valeurs valides ?}
    B -- non --> X[Message d'erreur]
    B -- oui --> C[Ajouter 10 % si étudiant]
    C --> D[Ajouter 15 % si fidélité de 5 ans ou plus]
    D --> E[Ajouter 5 € si prix supérieur à 100 €]
    E --> F[Soustraire le total, minimum 0 €]
    F --> G[Afficher le reçu]
```

## Exemple

![Exemple de reçu](assets/mini_reduction.svg)

## Tests

```bash
python -m unittest -v
```

| Test | Prix | Étudiant | Fidélité | Remise | À payer |
|---|---:|:---:|---:|---:|---:|
| `test_aucune_remise` | 80 € | non | 0 | 0 € | 80 € |
| `test_remise_etudiant` | 80 € | oui | 0 | 8 € | 72 € |
| `test_remise_fidelite` | 80 € | non | 5 | 12 € | 68 € |
| `test_prime_seule` | 150 € | non | 0 | 5 € | 145 € |
| `test_cumul_complet` | 150 € | oui | 5 | 42,50 € | 107,50 € |
| `test_limites_non_atteintes` | 100 € | non | 4 | 0 € | 100 € |
| `test_palier_depasse` | 101 € | non | 0 | 5 € | 96 € |

## À retenir

- `/` renvoie un `float`, `//` le quotient entier et `%` le reste.
- `2 ** 3 ** 2` vaut 512, car la puissance se lit de droite à gauche.
- Les `float` se comparent avec une tolérance : `0.1 + 0.2 == 0.3` est faux.
- `and` et `or` s'arrêtent dès que le résultat est certain.
