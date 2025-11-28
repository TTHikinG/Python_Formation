import math
from abc import ABC, abstractmethod
import re

# EXERCICE 1 : Polymorphisme par Héritage et Duck Typing

class Animal:
    """Classe de base (interface implicite)."""
    def parler(self):
        raise NotImplementedError("Cette méthode doit être redéfinie par les sous-classes.")

class Chien(Animal):
    def parler(self):
        return "Ouaf !"

class Chat(Animal):
    def parler(self):
        return "Miaou !"

class Vache(Animal):  # Extension 1
    def parler(self):
        return "Meuh !"

class Robot:  # Extension 2 (Duck Typing)
    """Implémente 'parler()' sans hériter d'Animal."""
    def parler(self):
        return "Bip bop. Je parle."

def faire_parler(animal):
    """Fonction polymorphique."""
    print(animal.parler())
# EXERCICE 2 : Polymorphisme par Abstraction (Formes Géométriques)
class Forme(ABC):
    """Classe abstraite (Interface) pour les formes géométriques."""
    @abstractmethod
    def aire(self):
        pass

    def __str__(self):
        return f"{self.__class__.__name__} – aire : {self.aire():.2f}"

class Cercle(Forme):
    def __init__(self, rayon):
        self.rayon = rayon

    def aire(self):
        return math.pi * self.rayon ** 2

class Rectangle(Forme):
    def __init__(self, largeur, hauteur):
        self.largeur = largeur
        self.hauteur = hauteur

    def aire(self):
        return self.largeur * self.hauteur

class Triangle(Forme):
    def __init__(self, base, hauteur):
        self.base = base
        self.hauteur = hauteur

    def aire(self):
        return 0.5 * self.base * self.hauteur
# EXERCICE 3 : Polymorphisme pour les Paiements (Héritage et Abstraction)
class Paiement(ABC):
    """Classe abstraite de base pour tous les modes de paiement."""
    def __init__(self, montant: float):
        if montant <= 0:
            raise ValueError("Le montant du paiement doit être positif.")
        self._montant = montant  # Attribut protégé

    @abstractmethod
    def payer(self) -> str:
        pass

class CarteBancaire(Paiement):
    def __init__(self, montant: float, numero: str, cvv: str):
        super().__init__(montant)
        # Vérifications simplifiées
        if not re.match(r'^\d{13,16}$', numero):
            raise ValueError("Numéro de carte invalide.")
        self._numero = numero
        self._cvv = cvv

    def payer(self) -> str:
        numero_masque = f"**** **** **** {self._numero[-4:]}"
        return (f"Paiement Carte Bancaire de {self._montant:.2f} € effectué. "
                f"Carte utilisée : {numero_masque}")

class PayPal(Paiement):
    def __init__(self, montant: float, email: str, token: str):
        super().__init__(montant)
        self._email = email
        self._token = token 

    def payer(self) -> str:
        return (f"Paiement PayPal de {self._montant:.2f} € effectué. "
                f"Compte : {self._email}")

class Crypto(Paiement):
    def __init__(self, montant: float, wallet_id: str, reseau: str):
        super().__init__(montant)
        self._wallet_id = wallet_id
        self._reseau = reseau.upper()

    def payer(self) -> str:
        return (f"Paiement Crypto de {self._montant:.2f} € effectué via le réseau {self._reseau}. "
                f"ID Portefeuille : {self._wallet_id[:6]}...")

def traiter_paiements(liste_paiements: list[Paiement]):
    """Traite une liste hétérogène de paiements."""
    for paiement in liste_paiements:
        confirmation = paiement.payer()
        print(f"[{paiement.__class__.__name__}] {confirmation}")

if __name__ == "__main__":
    
    print("=============================================")
    print("DÉMONSTRATION EXERCICE 1 : ANIMAUX & DUCK TYPING")
    print("=============================================")
    animaux_et_autres = [
        Chien(),
        Chat(),
        Vache(),
        Robot()
    ]
    for a in animaux_et_autres:
        faire_parler(a)
    
    print("\n" + "="*45)

    print("DÉMONSTRATION EXERCICE 2 : FORMES GÉOMÉTRIQUES")
    print("=============================================")
    formes = [
        Cercle(3),
        Rectangle(4, 5),
        Triangle(6, 2)
    ]
    for f in formes:
        print(f)
        
    print("\n" + "="*45)

    print("DÉMONSTRATION EXERCICE 3 : MOYENS DE PAIEMENT")
    print("=============================================")
    tous_les_paiements = [
        CarteBancaire(45.99, "15656625559856", "123"),
        PayPal(120.00, "utilisateur@mail.com", "api_token_xyz"),
        Crypto(88.50, "bc1q5p2v2j4x8m9d0c1b7a6f5e4d3c2b1a0", "BTC"),
        CarteBancaire(15.00, "555429654845648", "999"),
    ]
    traiter_paiements(tous_les_paiements)