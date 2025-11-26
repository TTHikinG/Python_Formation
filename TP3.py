import json
from datetime import datetime

# ===============================================
# A. Système de Gestion de Bibliothèque (Exercice 2)
# ===============================================

class Document:
    def __init__(self, titre, annee):
        self.titre = titre
        self.annee = annee

    def afficher(self):
        print(f"Document: {self.titre} ({self.annee})")

    def est_recent(self):
        """Vérifie si le document a été publié au cours des 5 dernières années."""
        annee_actuelle = datetime.now().year
        return (annee_actuelle - self.annee) <= 5

    def to_dict(self):
        """Méthode pour la sérialisation JSON."""
        return {
            "type": self.__class__.__name__,
            "titre": self.titre,
            "annee": self.annee
        }

class Livre(Document):
    def __init__(self, titre, annee, auteur):
        super().__init__(titre, annee)
        self.auteur = auteur

    def afficher(self):
        print(f"Livre: {self.titre} par {self.auteur} ({self.annee})")

    def to_dict(self):
        data = super().to_dict()
        data["auteur"] = self.auteur
        return data

class Magazine(Document):
    def __init__(self, titre, annee, numero):
        super().__init__(titre, annee)
        self.numero = numero

    def afficher(self):
        print(f"Magazine: {self.titre} No. {self.numero} ({self.annee})")

    def to_dict(self):
        data = super().to_dict()
        data["numero"] = self.numero
        return data

class Bibliotheque:
    """Contient et gère une collection de documents."""
    def __init__(self):
        self.collection = []

    def ajouter_document(self, document):
        self.collection.append(document)

    def afficher_collection(self):
        print("\n--- Collection de la Bibliothèque ---")
        for d in self.collection:
            d.afficher()

    def rechercher(self, titre_partiel):
        """Recherche et affiche les documents dont le titre contient le terme spécifié."""
        resultats = [d for d in self.collection if titre_partiel.lower() in d.titre.lower()]
        
        if resultats:
            print(f"\n--- Résultats de recherche pour '{titre_partiel}' ---")
            for r in resultats:
                r.afficher()
        else:
            print(f"\nAucun document trouvé contenant '{titre_partiel}'.")

    def enregistrer_json(self, nom_fichier="bibliotheque.json"):
        """Sérialise la collection et l'enregistre dans un fichier JSON."""
        data = [d.to_dict() for d in self.collection]
        with open(nom_fichier, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        print(f"\nCollection sauvegardée dans {nom_fichier}.")

# ===============================================
# B. Système de Gestion des Employés (Exercice 1)
# ===============================================

class Employe:
    def __init__(self, nom, salaire_base):
        self.nom = nom
        self.salaire_base = salaire_base

    def salaire_total(self):
        return self.salaire_base

    def __str__(self):
        return f"{self.nom} gagne {self.salaire_total()} €"

class Manager(Employe):
    def __init__(self, nom, salaire_base, prime):
        super().__init__(nom, salaire_base)
        self.prime = prime

    def salaire_total(self):
        return self.salaire_base + self.prime

class Developpeur(Employe):
    def __init__(self, nom, salaire_base, technologie):
        super().__init__(nom, salaire_base)
        self.technologie = technologie

    def salaire_total(self):
        bonus = 500 if self.technologie == 'Python' else 300
        return self.salaire_base + bonus

# --- Programme Principal d'Exécution ---
if __name__ == '__main__':
    
    # 1. Exécution du système de Bibliothèque
    biblio = Bibliotheque()
    biblio.ajouter_document(Livre("1984", 1949, "George Orwell"))
    # Note: Using datetime.now().year will assume 2025 for recency calculation based on current time
    biblio.ajouter_document(Magazine("Science & Vie", datetime.now().year, 456)) 
    biblio.ajouter_document(Livre("Le Petit Prince", 1943, "Antoine de Saint-Exupéry"))
    biblio.ajouter_document(Magazine("Nature", datetime.now().year - 6, 12)) 

    biblio.afficher_collection()
    print("\n--- Test est_recent() ---")
    for d in biblio.collection:
        print(f"'{d.titre}': Récence: {d.est_recent()}")
    
    biblio.rechercher("Prince")
    biblio.enregistrer_json()

    print("\n" + "="*50)

    # 2. Exécution du système de Gestion des Employés
    e = Employe("Alice", 2000)
    m = Manager("Bob", 2500, 800)
    d = Developpeur("Charlie", 2200, "Python")
    d2 = Developpeur("Dana", 2200, "Java")

    print("--- Test des salaires ---")
    for personne in [e, m, d, d2]:
        print(personne)