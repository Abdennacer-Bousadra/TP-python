class Personne :

    def __init__(self,nom,prenom,age):

        self.nom= nom 
        self.prenom= prenom
        self.age= age

    def afficher(self):
        print(f"Nom: {self.nom}, Prenom: {self.prenom}, Age: {self.age}")

class Professeur(Personne):
    def __init__(self,nom,prenom,age,matiere):
        super().__init__(nom,prenom,age)
        self.matiere=matiere

    def afficher(self):
        super().afficher()
        print(f"Matiere: {self.matiere}")

class Etudiant(Personne):
    def __init__(self, nom, prenom, age,niveau):
        super().__init__(nom, prenom, age)
        self.niveau=niveau

    def afficher(self):
        super().afficher() 
        print(f"Niveau: {self.niveau}")

class Administrateur(Personne):
    def __init__(self, nom, prenom, age,service):
        super().__init__(nom, prenom, age)           
        self.service=service
    def afficher(self):
        super().afficher()    
        print(f"Service: {self.service}")

p1= Personne("Ahmed" ,"el",20)
p1.afficher()
p2= Professeur("hajar" ,"Ait",30,"dev")
p2.afficher()
p3= Etudiant("ayman" ,"bou",21,"bac+2")
p3.afficher()
p4= Administrateur("fatima" ,"alaawi",35,"RH")
p4.afficher()