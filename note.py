class Note:
    def __init__(self, matiere, valeur):
        self.matiere = matiere
        self.valeur = valeur

notes = []

def ajouter_note(note):
    notes.append(note)

def afficher_notes():
    for n in notes:
        n.afficher()

def calculer_moyenne():
    if len(notes) == 0:
        return 0

    return sum(n.valeur for n in notes) / len(notes)