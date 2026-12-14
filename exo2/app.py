# Liste de dictionnaires (slide 32)
C = [
    {"nom": "compte1", "solde": 3000},
    {"nom": "compte2", "solde": 500},
    {"nom": "compte3", "solde": 1500},
]

# Ajouter de l'argent (slides 40 et 41)
def deposer(c: dict, somme: float) -> dict:
    # Montant positif (slides 34 et 35)
    if somme > 0:
        c["solde"] += somme
    # Retourner le compte (slide 31)
    return {"compte": c["nom"], "solde": c["solde"]}

# Retirer de l'argent (slides 40 et 41)
def retirer(c: dict, somme: float) -> dict:
    # Vérifier le montant (slides 34 et 35)
    if somme > 0 and somme <= c["solde"]:
        c["solde"] -= somme
    return {"compte": c["nom"], "solde": c["solde"]}

# Total des soldes (slides 40 et 41)
def afficher(c: list) -> dict:
    # Variable pour le total (slide 24)
    total = 0
    # Boucle (slide 38)
    for compte in c:
        # Addition (slides 31 et 34)
        total += compte["solde"]
    # Affichage (slide 55)
    print(f"Total : {total}")
    return {"total": total}

# Soldes de 1000 ou plus (slides 40 et 41)
def filtre1000(c: list) -> list:
    # Liste en compréhension (slide 39)
    return [{"compte": x["nom"], "solde": x["solde"]} for x in c if x["solde"] >= 1000]

# Trier les comptes (slides 40 et 41)
def trier(c: list) -> list:
    # Tri du plus grand au plus petit avec lambda (slide 42)
    comptes = sorted(c, key=lambda x: x["solde"], reverse=True)
    # Liste en compréhension (slide 39)
    return [{"compte": x["nom"], "solde": x["solde"]} for x in comptes]

# Début du programme (slide 55)
if __name__ == "__main__":
    # Affichage avec print (slide 16)
    print(deposer(C[0], 200))
    print(retirer(C[1], 100))
    afficher(C)
    print(filtre1000(C))
    print(trier(C))