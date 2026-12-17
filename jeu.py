"""Les règles du jeu, communes au joueur humain (jalon 1) et à l'agent (jalon 2)."""
import time

from personnage import Personnage
from guerrier import Guerrier
from monstre import BESTIAIRE, creer_monstre
from labyrinthe import Labyrinthe, MUR, POTION
from magicien import Magicien
from archer import Archer

def combat(heros: Personnage, monstre: Personnage) -> bool:
    """Combat automatique au tour par tour : le héros frappe, puis le monstre riposte
    s'il est encore vivant, jusqu'à ce que l'un des deux meure. On affiche chaque coup.
    Retourne True si le héros a gagné.
    Pour un Guerrier, affichez le calcul de l'armure, par exemple :
        Gobelin inflige 3 dégâts - 2 bloqués par l'armure = 1 PV perdus -> Conan (39/40 PV)
    (isinstance(heros, Guerrier) dit si le héros est un Guerrier ; get_armure() donne son armure)."""
    print(f"*** {heros} affronte {monstre} ! ***")
    while heros.get_pv()>0 and monstre.get_pv()>0 :
        Res=False
        degats=heros.attaquer()
        print(degats)
        monstre.subir_degats(degats)
        if monstre.get_pv()==0:
            Res=True
        else:
            Degats_monstre=monstre.attaquer()
            print(Degats_monstre )
            heros.subir_degats(Degats_monstre)
            if isinstance(heros, Guerrier):
                print(heros.get_armure())
    return Res
              


    


def entrer_case(heros: Personnage, labyrinthe: Labyrinthe, position: tuple[int, int]) -> bool:
    """Le héros veut entrer dans la case `position`. Applique les règles et retourne True
    s'il est entré dans la case :
    - mur : afficher « Aïe, un mur ! », il n'entre pas ;
    - monstre (symbole dans BESTIAIRE => créer le montre) : combat ; s'il gagne, la case est vidée et il entre ;
    - potion : il la boit, la case est vidée, il entre ;
    - sinon (couloir, sortie) : il entre."""
    l, c = position
    case = labyrinthe.get_case(l, c)
    def entrer_case(heros: Personnage, labyrinthe: Labyrinthe, position: tuple[int, int]) -> bool:
      res=False
      if case == MUR:
        print("Aïe, un mur !")
      elif case in BESTIAIRE:
        monstre = creer_monstre(case)
        resultat = combat(heros, monstre)
        if resultat == True:   # Si le héros gagne le combat
            labyrinthe.vider_case(l, c)
            res=True
        else:
            res=False
      elif case == POTION:
        heros.boire_potion()
        labyrinthe.vider_case(l, c)
        res= True

      else:        # CAS 4 : La case est un couloir ou une sortie
        res= True
      return res
   
