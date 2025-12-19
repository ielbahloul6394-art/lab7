def saluer():
    print("Bonjour depuis une fonction !")

saluer()  # On "appelle" la fonction : Python exécute le bloc indenté.
def bonjour(prenom):
    print(f"Salut {prenom} !")

bonjour("Alice")
bonjour("Mohamed")
def additionner(a, b):
    total = a + b
    return total

resultat = additionner(3, 5)
print("Résultat :", resultat)
def calcul_ttc(prix_ht, taux=0.2):
    prix_ttc = prix_ht * (1 + taux)
    return prix_ttc

print(calcul_ttc(100))           # utilise le taux par défaut (20 %)
print(calcul_ttc(100, 0.055))    # nouveau taux
print(calcul_ttc(prix_ht=50, taux=0.1))  # arguments nommés
def somme(*args):
    total = 0
    for valeur in args:
        total += valeur
    return total

print(somme(1, 2))
print(somme(1, 2, 3, 4))
def test_locale():
    message = "Je suis locale"
    print(message)

test_locale()
print(message)  # provoque une erreur (NameError)
compteur = 0

def incrementer():
    global compteur
    compteur += 1

incrementer()
incrementer()
print(compteur)  # 2
compteur = 0

def incrementer(valeur):
    return valeur + 1

compteur = incrementer(compteur)
def moyenne(notes):
    """Calcule la moyenne d'une liste de notes (retourne 0 si vide)."""
    if not notes:
        return 0
    return sum(notes) / len(notes)
def appliquer_bonus(notes, bonus=1):
    """Renvoie une nouvelle liste avec un bonus, limité à 20."""
    return [min(note + bonus, 20) for note in notes]
def filtrer_notes(notes, seuil):
    """Conserve uniquement les notes ≥ seuil."""
    return [note for note in notes if note >= seuil]
def rapport(notes, bonus=1, seuil=12, titre="Rapport des notes"):
    """Génère un rapport texte regroupant les infos principales."""
    notes_bonus = appliquer_bonus(notes, bonus)
    notes_valides = filtrer_notes(notes, seuil)

    lignes = [
        f"=== {titre} ===",
        f"Notes originales : {notes}",
        f"Notes bonus (+{bonus}) : {notes_bonus}",
        f"Moyenne initiale : {moyenne(notes):.2f}",
        f"Moyenne bonus : {moyenne(notes_bonus):.2f}",
        f"Notes ≥ {seuil} : {notes_valides} (total {len(notes_valides)})"
    ]
    return "\n".join(lignes)
if __name__ == "__main__":
    notes = [12, 9, 15, 8, 17, 13, 19, 10]
    print(rapport(notes))
    print(rapport(notes, bonus=2, seuil=14, titre="Rapport avancé"))
