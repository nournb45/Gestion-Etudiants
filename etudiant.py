class Etudiant:
    def __init__(self, nom, prenom, age):
        self.nom = nom
        self.prenom = prenom
        self.age = age

    def afficher(self):
        print(self.nom, self.prenom, self.age)


etudiants = []

def ajouter_etudiant(etudiant):
    etudiants.append(etudiant)

def supprimer_etudiant(nom):
    global etudiants
    etudiants = [e for e in etudiants if e.nom != nom]

def afficher_etudiants():
    for e in etudiants:
        e.afficher()