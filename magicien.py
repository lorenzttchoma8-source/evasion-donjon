from personnage import Personnage


class Magicien(Personnage):
    """Lance une boule de feu (12 dégâts, coûte 5 de mana). Sans assez de mana : coup de bâton (2 dégâts)."""

    def __init__(self, nom: str, pv: int, mana: int) -> None:
        super().__init__(nom, pv)
        # À COMPLÉTER : attributs _mana et _mana_max (le mana de départ est aussi le maximum)
        self._mana=mana
        self._mana_max=mana
        

    def get_mana(self) -> int:
        return self._mana
        
    def attaquer(self) -> int:
        if self._mana>=5:
           self._mana-=5
           return 12 #Boule de feu
        return 2 # coups de baton

    def boire_potion(self) -> None:
        self._mana=self._mana_max
        # À COMPLÉTER : comme tout le monde (appeler la méthode du parent)... ET le mana revient au maximum
        

    def __str__(self) -> str:
        return f"{super().__str__()} [{self._mana}/{self._mana_max} mana]"
        
