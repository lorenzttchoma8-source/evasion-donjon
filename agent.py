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
        file: list[Noeud] = [racine]          # la file du TD9-10 : enfiler = append, défiler = pop(0)
         # Tant que la file n'est pas vide
        while len(file) > 0:
               # Défiler le premier noeud
               noeud = file.pop(0)
               # Récupérer la position du noeud
               position = noeud.get_position()
               # Récupérer les voisins de cette position
               voisins = self._labyrinthe.voisins(position)
               # Pour chaque voisin
               for voi in voisins:
                # Si le voisin n'est pas déjà dans l'arbre
                if voi not in deja_dans_arbre:
                    # Créer l'enfant en précisant son parent
                    enfant = Noeud(voi, parent=noeud)
                    # Ajouter l'enfant aux enfants du noeud
                    noeud.ajouter_enfant(enfant)
                    # Mémoriser la position du voisin
                    deja_dans_arbre.append(voisins)
                    # Enfiler l'enfant
                    file.append(enfant)

                 # Retourner la racine
        return racine
                   
        
                   

    def chercher_sortie(self, racine: Noeud) -> Noeud | None:
        """Parcours en largeur de l'arbre, comme affichage_largeur() au TD9-10, mais au lieu d'afficher
        chaque nœud, on s'arrête au premier nœud qui est sur la SORTIE et on le retourne.
        None si la sortie n'est pas dans l'arbre."""
         # Initialiser la file avec la racine
        file = [racine]

            # Tant qu'il reste des noeuds à étudier
        while len(file) > 0:

                # Retirer le premier noeud
                noeud = file.pop(0)

                # Récupérer ses coordonnées
                l, c = noeud.get_position()

                # Vérifier si la case correspond à la sortie
                if self._labyrinthe.get_case(l, c) == SORTIE:
                    return noeud

                # Ajouter les enfants du noeud dans la file
                for enfant in noeud.get_enfants():
                    file.append(enfant)

        # Si aucune sortie n'a été trouvée
        return None
         
        

    def plus_court_chemin(self, a_eviter: list[tuple[int, int]] | None = None) -> list[tuple[int, int]]:
        """Construit l'arbre, cherche le nœud de la sortie, puis remonte de parent en parent
        jusqu'à la racine. Retourne la liste des positions, du départ à la sortie ([] si pas de chemin)."""
         # Construire l'arbre du labyrinthe
        racine = self.construire_arbre()
        # Chercher le noeud correspondant à la sortie
        noeud = self.chercher_sortie(racine)
        
        # Créer une liste vide pour stocker le chemin
        chemin= []
        # Remonter de parent en parent
        while noeud != None:
             # Ajouter la position du noeud au chemin
            chemin.append(noeud.get_position())
            # Passer au parent du noeud
            noeud = noeud.get_parent()
        # Inverser le chemin
        chemin.reverse()
        return chemin
        
        

    def suivre(self, chemin: list[tuple[int, int]], pause: float = 0.2) -> None:
        """Joue le chemin pour de vrai, case par case, avec entrer_case() (les mêmes règles que le joueur),
        en affichant toute la carte à chaque pas (time.sleep(pause) pour avoir le temps de voir).
        S'arrête si le héros meurt ou atteint la sortie."""
        for position in chemin[1:]:

            # Essayer d'entrer dans la case
            entrer_case(self._heros,self._labyrinthe,position)
            # Vérifier si le héros est mort
            if self._heros.get_pv() == 0:
                return False
            # Actualiser la position du héros
            self._position = position
           
            self._labyrinthe.afficher(self._position)
            
            time.sleep(pause)
          
            # Récupérer les coordonnées
            l, c = position
            # Vérifier si le héros a atteint la sortie
            if self._labyrinthe.get_case(l, c) == SORTIE:
                print("Sortie atteinte !")
            return True
        
        

    #---------------- Étape 6 : le chemin sûr ----------------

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
