import random

from personnage import Personnage


class Archer(Personnage):
    """Tire des flèches (10 dégâts si le tir réussit). Sans flèche : coup de dague (2 dégâts)."""

    def __init__(self, nom: str, pv: int, dexterite: float, fleches: int) -> None:
        super().__init__(nom, pv)
        # À COMPLÉTER (s'inspirer du constructeur de Guerrier)
        # dexterite : probabilité de toucher, dans ]0, 1]
        self._dexterite= dexterite 
        self._fleches= fleches 
        

    def get_fleches(self) -> int:
        return self._fleches
        

    def attaquer(self) -> int:
        if self._fleches==0:
            return 2
        if random.random() < self._dexterite:
            self._fleches=self._fleches-1
            return 10
        else:
            self._fleches=self._fleches-1
            return 0

        # À COMPLÉTER
        # - sans flèche : coup de dague, 2 dégâts
        # - sinon : on consomme une flèche ; le tir touche (10 dégâts) si random.random() < dextérité,
        #   sinon il est raté (0 dégât)
        

    def __str__(self) -> str:
        # Exemple : "Robin (40/40 PV) [15 flèches]"  ->  super().__str__() donne déjà le début !
        # À COMPLÉTER
        return f"{super().__str__()} [{self._fleches} flèches]"
