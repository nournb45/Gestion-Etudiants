class Note:
    def __init__(self, matiere, valeur):
        self.matiere = matiere
        self.valeur = valeur

    def afficher(self):
        print("Matiere :", self.matiere)
        print("Note :", self.valeur)