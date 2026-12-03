class Etudiant:
    def __init__(self, nom, prenom, age):
        self.nom = nom
        self.prenom = prenom
        self.age = age

    def afficher(self):
        print("Nom :", self.nom)
        print("Prenom :", self.prenom)
        print("Age :", self.age)