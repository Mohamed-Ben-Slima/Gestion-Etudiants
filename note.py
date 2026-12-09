class Note:
    def __init__(self, matricule, valeur):
        self.matricule = matricule
        self.valeur = valeur

    def afficher(self):
        print(f"Matricule : {self.matricule}, Note : {self.valeur}")


class GestionNotes:
    def __init__(self):
        self.notes = []

    def ajouter(self, note):
        self.notes.append(note)

    def afficher(self):
        for n in self.notes:
            n.afficher()

    def moyenne(self):
        if len(self.notes) == 0:
            return 0

        return sum(n.valeur for n in self.notes) / len(self.notes)