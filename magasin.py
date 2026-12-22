# ============================================================
# magasin.py
# Système de gestion des ventes — GameZone Inc.
# ============================================================
# Ce code a été écrit par un stagiaire. Il fonctionne, mais il
# est difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================

#============================================================
# Patron Composite
#============================================================
from abc import ABC, abstractmethod


class ComposantVentes(ABC):
    """Interface commune aux feuilles et aux composites."""

    @property
    @abstractmethod
    def nom(self) -> str:
        pass
        

    @abstractmethod
    def ventes_totales(self) -> float:
        pass

    @abstractmethod
    def nombre_transactions(self) -> int:
        pass

    @abstractmethod
    def afficher(self, indent: int = 0) -> None:
        pass


class Feuille(ComposantVentes):
    """Classe de base pour les composants sans enfants."""


class Composite(ComposantVentes):
    """Classe de base pour les composants pouvant contenir d'autres composants."""

    def __init__(self, nom: str):
        self._nom = nom
        self._enfants: list[ComposantVentes] = []

    @property
    def nom(self) -> str:
        return self._nom

    @property
    def enfants(self) -> tuple[ComposantVentes, ...]:
        return tuple(self._enfants)

    def ajouter(self, enfant: ComposantVentes) -> None:
        if not isinstance(enfant, ComposantVentes):
            raise TypeError("Le composant doit implémenter ComposantVentes")
        if enfant is self:
            raise ValueError("Un composite ne peut pas s'ajouter lui-même")
        if enfant in self._enfants:
            raise ValueError("Ce composant est déjà présent")
        self._enfants.append(enfant)

    def retirer(self, enfant: ComposantVentes) -> None:
        self._enfants.remove(enfant)

    def vider(self) -> None:
        self._enfants.clear()

    def ventes_totales(self) -> float:
        return sum((enfant.ventes_totales() for enfant in self._enfants), 0.0)

    def nombre_transactions(self) -> int:
        return sum(enfant.nombre_transactions() for enfant in self._enfants)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(
            f"{prefix}{self.nom} — {self.ventes_totales():.2f} $ "
            f"({self.nombre_transactions()} transactions)"
        )
        for enfant in self._enfants:
            enfant.afficher(indent + 1)


# ============================================================
# Registre des ventes
# ============================================================

class RegistreVentes:
    """Registre unique des ventes de l'application."""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._ventes = []
        return cls._instance

    def enregistrer(self, employe_nom: str, montant: float, categorie: str) -> None:
        if montant < 0:
            raise ValueError("Le montant d'une vente doit être positif")
        if not employe_nom or not categorie:
            raise ValueError("Le nom de l'employé et la catégorie sont requis")
        self._ventes.append({
            "employe": employe_nom,
            "montant": float(montant),
            "categorie": categorie,
        })

    def total_par_categorie(self) -> dict[str, float]:
        totaux: dict[str, float] = {}
        for vente in self._ventes:
            categorie = vente["categorie"]
            totaux[categorie] = totaux.get(categorie, 0.0) + vente["montant"]
        return totaux

    def historique(self) -> list[dict]:
        return list(self._ventes)

    def vider(self) -> None:
        """Efface toutes les ventes enregistrées."""
        self._ventes.clear()





def enregistrer_vente(employe_nom: str, montant: float, categorie: str) -> None:
    RegistreVentes().enregistrer(employe_nom, montant, categorie)


def total_par_categorie() -> dict[str, float]:
    return RegistreVentes().total_par_categorie()


def historique() -> list[dict]:
    return RegistreVentes().historique()


# ============================================================
# Employé
# ============================================================

class Employe(Feuille):
    def __init__(self, nom: str, registre: RegistreVentes | None = None):
        self._nom = nom
        self._registre = registre or RegistreVentes()

    @property
    def nom(self) -> str:
        return self._nom

    def ventes_totales(self) -> float:
        return sum(
            vente["montant"]
            for vente in self._registre._ventes
            if vente["employe"] == self._nom
        )

    def nombre_transactions(self) -> int:
        return sum(
            1
            for vente in self._registre._ventes
            if vente["employe"] == self._nom
        )

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(
            f"{prefix}👤 {self._nom} — {self.ventes_totales():.2f} $ "
            f"({self.nombre_transactions()} transactions)"
        )


# ============================================================
# Sucrursale, Région et Compagnie
# ============================================================

class Succursale(Composite):
    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(
            f"{prefix}🏬 Succursale : {self.nom} — {self.ventes_totales():.2f} $ "
            f"({self.nombre_transactions()} transactions)"
        )
        for enfant in self._enfants:
            enfant.afficher(indent + 1)


class Region(Composite):
    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(
            f"{prefix}🗺️ Région : {self.nom} — {self.ventes_totales():.2f} $ "
            f"({self.nombre_transactions()} transactions)"
        )
        for enfant in self._enfants:
            enfant.afficher(indent + 1)


class Compagnie(Composite):
    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(
            f"{prefix}🏢 Compagnie : {self.nom} — {self.ventes_totales():.2f} $ "
            f"({self.nombre_transactions()} transactions)"
        )
        for enfant in self._enfants:
            enfant.afficher(indent + 1)


# ============================================================
# Programme principal — pour tester
# ============================================================

if __name__ == "__main__":
    # Ventes
    enregistrer_vente("Alice", 59.99, "Jeux vidéo")
    enregistrer_vente("Alice", 24.50, "Cartes à collectionner")
    enregistrer_vente("Bob",   89.99, "Jeux vidéo")
    enregistrer_vente("Carol", 44.00, "Jeux de société")
    enregistrer_vente("Carol", 12.75, "Cartes à collectionner")

    # Employés
    alice = Employe("Alice")
    bob   = Employe("Bob")
    carol = Employe("Carol")

    # Succursales
    montreal = Succursale("Montréal-Centre")
    montreal.ajouter(alice)
    montreal.ajouter(bob)

    laval = Succursale("Laval")
    laval.ajouter(carol)

    # Région et compagnie
    quebec = Region("Québec")
    quebec.ajouter(montreal)
    quebec.ajouter(laval)

    gamezone = Compagnie("GameZone Inc.")
    gamezone.ajouter(quebec)

    # Affichage
    gamezone.afficher()
    print()
    print(f"Ventes totales : {gamezone.ventes_totales():.2f} $")
    print(f"Nombre de transactions : {gamezone.nombre_transactions()}")
    print(f"Totaux par catégorie : {total_par_categorie()}")
