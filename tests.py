"""Tests : lancer « python tests.py ». À compléter avec VOS propres tests (au moins un par classe)."""
from guerrier import Guerrier
from magicien import Magicien
from archer import Archer
from monstre import Monstre
from labyrinthe import Labyrinthe, MUR, VIDE

print("avec Conan")
conan = Guerrier("Conan", 40, 6)
conan.subir_degats(5)
if conan.get_pv() != 37 :       # l'armure a absorbé 2 dégâts
    print("KO")
conan.subir_degats(1)
if conan.get_pv() != 37 :       # l'armure a tout absorbé 
    print("OK")
conan.subir_degats(100)
if conan.get_pv() != 0 :        # pas de PV négatifs
    print("KO")
if conan.attaquer() != 6 :
    print("KO")

print("avec Merlin")
merlin = Magicien("Merlin", 30, 12)
if merlin.attaquer() != 12:
    print("KO")
merlin.attaquer()
if merlin.attaquer() != 2:     # plus assez de mana : coup de bâton
    print("KO")
merlin.boire_potion()
if merlin.get_mana() != 12:
    print("KO")

print("avec Robin")
Robin = Archer("Robin", 40,1,4)
X=Robin.attaquer()
if X == 10: 
    print("10 degats")
elif X == 0:
    print("Attack échoué")
elif X == 2:
    print("Dague")


print("avec monstre")
Dragon = Monstre("Dragon", 35, 4, 9)
Dragon.attaquer()
if (4 <= Dragon.attaquer() <= 9):
    print("OK")

lab = Labyrinthe("niveaux/niveau1.txt")

    # 1. Vérifier que le départ a bien été trouvé et remplacé par un couloir vide
depart: tuple[int, int] = lab.get_depart()
assert depart != (0, 0), "La position de départ H n'a pas été trouvée"
l_dep, c_dep = depart
assert lab.get_case(l_dep, c_dep) == VIDE, "La case de départ doit être vidée"

    # 2. Vérifier la gestion des limites (en dehors de la grille -> MUR)
assert lab.get_case(-1, 0) == MUR, "Une case hors limite doit retourner MUR"
assert lab.get_case(999, 999) == MUR, "Une case hors limite doit retourner MUR"

    # 3. Vérifier vider_case sur une case contenant un élément (ex. une potion ou un monstre)
lab.vider_case(1, 1)
assert lab.get_case(1, 1) == VIDE, "vider_case doit remplacer le contenu par VIDE"

    # 4. Vérifier visuellement les affichages dans le terminal
print("--- Test decrire() au départ ---")
lab.decrire(depart)

print("\n--- Test afficher() en mode lumière ---")
lab.afficher(depart)
print("OK : test_labyrinthe réussi !")



# Jalon 2 : enlever les # devant les lignes suivantes
# print("Jalon 2")
# from labyrinthe import Labyrinthe
# from agent import Agent
# agent = Agent(Guerrier("Agent", 40, 6), Labyrinthe("niveaux/niveau2.txt"))
# if agent.pertes_au_pire("D") != 35:
#     print("KO")
# sortie = agent.chercher_sortie(agent.construire_arbre())
# if sortie is None or sortie.profondeur() != 20:   # la sortie est à 20 pas de la racine
#     print("KO")
# if len(agent.plus_court_chemin()) - 1 != 20:      # 20 pas
#     print("KO")

print("Fin des tests. Se sont-ils tous bien passés ???")




# Question point 7 : niveau 2
# Que se passe-t-il en le lançant plusieurs fois ?
# Les dégâts du monstre sont aléatoires, donc le nombre de PV perdus par le héros peut varier d'une partie à l'autre.
# Pourquoi ?
# L'agent choisit le chemin le plus court, mais ce n'est pas forcément le chemin le plus sûr. Il peut donc rencontrer des monstres qui infligent des dégâts aléatoires, ce qui entraîne une variation du nombre de PV perdus par le héros à chaque partie.