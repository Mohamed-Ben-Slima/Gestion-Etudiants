from etudiant import Etudiant
from note import Note

def afficher_message():
    print("Bienvenue dans la gestion des étudiants et des notes")

>>>>>>> feature-note
e1 = Etudiant("Ali", "Ahmed", 1)
n1 = Note(1, 15)

afficher_message()
e1.afficher()
n1.afficher()