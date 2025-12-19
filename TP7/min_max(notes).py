import json

def min_max(notes):
    if not notes:
        return None
    return (min(notes), max(notes))


def normaliser(notes, sur=20):
    if not notes:
        return []
    note_max = max(notes)
    return [round((n / note_max) * sur, 2) for n in notes]


def moyenne(notes):
    if not notes:
        return 0
    return sum(notes) / len(notes)


def generer_rapport(notes):
    notes_sur_20 = normaliser(notes, 20)
    mini, maxi = min_max(notes_sur_20)

    rapport = {
        "notes_originales": notes,
        "notes_sur_20": notes_sur_20,
        "moyenne": round(moyenne(notes_sur_20), 2),
        "min": mini,
        "max": maxi
    }
    return rapport


def sauvegarder_rapport(rapport, fichier="rapport_notes.json"):
    with open(fichier, "w", encoding="utf-8") as f:
        json.dump(rapport, f, indent=4, ensure_ascii=False)


def charger_rapport(fichier="rapport_notes.json"):
    try:
        with open(fichier, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return None


def afficher_rapport(rapport):
    print("\n===== RAPPORT =====")
    print(f"Notes originales : {rapport['notes_originales']}")
    print(f"Notes sur 20     : {rapport['notes_sur_20']}")
    print(f"Moyenne          : {rapport['moyenne']}")
    print(f"Min              : {rapport['min']}")
    print(f"Max              : {rapport['max']}")


def main():
    notes = [78, 65, 90, 82, 70]  # notes sur 100

    rapport = generer_rapport(notes)
    afficher_rapport(rapport)
    sauvegarder_rapport(rapport)

    print("\nRapport sauvegardé dans 'rapport_notes.json'")

    ancien = charger_rapport()
    if ancien:
        print("\nRapport chargé depuis le fichier :")
        afficher_rapport(ancien)


if __name__ == "__main__":
    main()
