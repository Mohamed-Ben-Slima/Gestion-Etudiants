class Etudiant:
    def __init__(self, nom, prenom, matricule):
        self.nom = nom
        self.prenom = prenom
        self.matricule = matricule

    def afficher(self):
        print(f"{self.nom} {self.prenom} - {self.matricule}")