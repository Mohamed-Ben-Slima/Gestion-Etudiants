class Etudiant:
    def __init__(self, nom, prenom, matricule):
        self.nom = nom
        self.prenom = prenom
        self.matricule = matricule

    def afficher(self):
        print(f"{self.nom} {self.prenom} - {self.matricule}")  # correction bug etudiant


class GestionEtudiants:
    def __init__(self):
        self.etudiants = []

    def ajouter(self, etudiant):
        self.etudiants.append(etudiant)

    def supprimer(self, matricule):
        self.etudiants = [
            e for e in self.etudiants
            if e.matricule != matricule
        ]

    def afficher_tous(self):
        for e in self.etudiants:
            e.afficher()# modification en cours
# autre modification
