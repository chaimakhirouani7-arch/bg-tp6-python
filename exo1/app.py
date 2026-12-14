# Liste (slide 26) et tuples (slide 28)
students = [
    (1000, "JOHN", "DOE", 14, 5),
    (2000, "BOB", "CARLTON", 7, 1),
    (3000, "RAYANE", "SMITH", 13, 3),
]

# Fonction B (slides 40 et 41)
def B(note: float) -> bool:
    # Note 10 ou plus (slide 34)
    return note >= 10

# Fonction A (slides 40 et 41)
def A(students: list) -> list:
    # Liste vide (slide 26)
    resultat = []
    # Boucle (slide 38)
    for s in students:
        # s[3] = la note (slide 28)
        # Condition (slide 35) et variable (slide 24)
        if B(s[3]):
            decision = "ADMIS"
        else:
            decision = "AJOURNE"
        # Ajouter à la liste (slides 27 et 31)
        resultat.append({"mat": s[0], "result": decision})
    return resultat

# Fonction C (slide 40)
def C(students: list):
    # Boucle (slide 38)
    for s in students:
        # Condition (slide 35)
        if B(s[3]):
            # Affichage (slide 55)
            print(f"{s[0]}: ADMIS")
        else:
            print(f"{s[0]}: AJOURNE")

# Début du programme (slide 55)
if __name__ == "__main__":
    C(students)





 