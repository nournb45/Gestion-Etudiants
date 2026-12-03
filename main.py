from etudiant import Etudiant
from note import Note

def afficher_message():
    print("Bienvenue dans la gestion des étudiants")

etudiant1 = Etudiant("Ben Ali", "Ahmed", 21)
note1 = Note("Python", 15)

afficher_message()
etudiant1.afficher()
note1.afficher()