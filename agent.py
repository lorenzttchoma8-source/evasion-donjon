"""JALON 2 : un agent qui connaît toute la carte et joue tout seul (toujours un Guerrier)."""
import math
import time

from guerrier import Guerrier
from monstre import BESTIAIRE, creer_monstre
from labyrinthe import Labyrinthe, POTION, SORTIE
from jeu import entrer_case
from noeud import Noeud


class Agent:
    def __init__(self, heros: Guerrier, labyrinthe: Labyrinthe) -> None:
        self._heros: Guerrier = heros
        self._labyrinthe: Labyrinthe = labyrinthe

    def construire_arbre(self, a_eviter: list[tuple[int, int]] | None = None) -> Noeud:
        """Construit l'arbre des chemins, niveau par niveau, à partir du départ (la racine).
        Chaque case n'apparaît qu'UNE fois dans l'arbre (voir le pseudo-code dans le sujet).
        Étape 6 : les cases dont le symbole est dans `eviter` sont traitées comme des murs."""
        if a_eviter is None:              # 1. si rien n'est passé, liste vide
            a_eviter = []
        racine = Noeud(self._labyrinthe.get_depart())
        deja_dans_arbre: list[tuple[int, int]] = [racine.get_position()]
        file: list[Noeud] = [racine]
        while file:
            noeud = file.pop(0)
            for voisin in self._labyrinthe.voisins(noeud.get_position()):
                # 2. c'est ici qu'on exclut les cases de a_eviter :
                if voisin not in deja_dans_arbre and voisin not in a_eviter:
                    enfant = Noeud(voisin, parent=noeud)
                    noeud.ajouter_enfant(enfant)
                    deja_dans_arbre.append(voisin)
                    file.append(enfant)
        return racine

    def chercher_sortie(self, racine: Noeud) -> Noeud | None:
        """Parcours en largeur de l'arbre, comme affichage_largeur() au TD9-10, mais au lieu d'afficher
        chaque nœud, on s'arrête au premier nœud qui est sur la SORTIE et on le retourne.
        None si la sortie n'est pas dans l'arbre."""
        file: list[Noeud] = [racine]
        while file:
            noeud = file.pop(0)
            if self._labyrinthe.get_case(*noeud.get_position()) == SORTIE:
                return noeud
            for enfant in noeud.get_enfants():
                file.append(enfant)

        # À COMPLÉTER
        pass

    def plus_court_chemin(self, a_eviter: list[tuple[int, int]] | None = None) -> list[tuple[int, int]]:
        """Construit l'arbre, cherche le nœud de la sortie, puis remonte de parent en parent
        jusqu'à la racine. Retourne la liste des positions, du départ à la sortie ([] si pas de chemin)."""
        racine = self.construire_arbre(a_eviter)
        noeud_sortie = self.chercher_sortie(racine)
        if noeud_sortie is None:
            return []
        chemin: list[tuple[int, int]] = []
        courant: Noeud | None = noeud_sortie
        while courant is not None:
            chemin.insert(0, courant.get_position())
            courant = courant.get_parent()
        assert len(chemin) - 1 == noeud_sortie.profondeur()
        return chemin
        # À COMPLÉTER
        return []

    def suivre(self, chemin: list[tuple[int, int]], pause: float = 0.2) -> None:
        """Joue le chemin pour de vrai, case par case, avec entrer_case() (les mêmes règles que le joueur),
        en affichant toute la carte à chaque pas (time.sleep(pause) pour avoir le temps de voir).
        S'arrête si le héros meurt ou atteint la sortie."""
        for pos in chemin[1:]:  # on saute la première case (le départ)
            if not self._heros.est_vivant():
                print("GAME OVER !")
                return
            entrer_case(self._heros, self._labyrinthe, pos)
            self._labyrinthe.afficher(pos)
            print(self._heros)
            if self._labyrinthe.get_case(*pos) == SORTIE:
                print("VICTOIRE !")
                return
            time.sleep(pause)
        # À COMPLÉTER
        pass

    # ---------------- Étape 6 : le chemin sûr ----------------

    def pertes_au_pire(self, symbole: str) -> int:
        """PV perdus par le guerrier contre ce monstre si le monstre frappe toujours au maximum.
        Le guerrier frappe en premier : il lui faut tours = math.ceil(pv_du_monstre / force) coups,
        donc le monstre riposte (tours - 1) fois, de (degats_max - armure) à chaque fois (jamais négatif).
        Exemple : contre un Dragon -> 35."""
        monstre = creer_monstre(symbole)
        tours = math.ceil(monstre.get_pv() / self._heros.get_force())
        degats_par_coup = max(monstre.get_degats_max() - self._heros.get_armure(), 0)
        return (tours - 1) * degats_par_coup
        # À COMPLÉTER
        pass

    def pv_au_pire(self, chemin: list[tuple[int, int]]) -> int:
        """PV restants à la sortie si on suit ce chemin « au pire » :
        un monstre enlève ses pertes au pire, une potion rend 15 PV (sans dépasser le maximum).
        Retourne 0 si le guerrier meurt en route."""
        pv = self._heros.get_pv()
        pv_max = self._heros.get_pv_max()
        for pos in chemin[1:]:  # on saute la première case (le départ
            symbole = self._labyrinthe.get_case(*pos)
            if symbole in BESTIAIRE:
                pv -= self.pertes_au_pire(symbole)
                if pv <= 0:
                    return 0    
            elif symbole == POTION:
                pv = min(pv + 15, pv_max)
        return pv
        # À COMPLÉTER
        pass
