class Note:
    def __init__(self, matricule, valeur):
        self.matricule = matricule
        self.valeur = valeur

    def afficher(self):
        print(f"Matricule : {self.matricule}, Note : {self.valeur}")