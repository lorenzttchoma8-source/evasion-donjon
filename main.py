"""L'Évasion du Donjon - point d'entrée du jeu : python main.py"""
from personnage import Personnage
from guerrier import Guerrier
from archer import Archer
from magicien import Magicien
from labyrinthe import Labyrinthe, DIRECTIONS, SORTIE
from jeu import entrer_case
from agent import Agent          # jalon 2 : enlever le # au début de cette ligne


def choisir(question: str, reponses: list[str]) -> str:
    """Pose la question jusqu'à obtenir une des réponses autorisées (fourni)."""
    choix = ""
    while choix not in reponses:
        choix = input(question).strip().lower()
    return choix


def choisir_heros() -> Personnage:
    """Demande la classe et le nom du héros, et le crée.
    Héros conseillés : Guerrier(nom, 40, 6), Archer(nom, 40, 0.85, 15), Magicien(nom, 30, 40)."""
    choix = choisir("Votre héros : 1. Guerrier   2. Archer   3. Magicien\n> ", ["1", "2", "3"])
    nom = input("Son nom : ").strip()
    if choix == "1":
        return Guerrier(nom, 40, 6)
    elif choix == "2":
        return Archer(nom, 40, 0.85, 15)
    else:
        return Magicien(nom, 30, 40)


def jouer(heros: Personnage, labyrinthe: Labyrinthe, lumiere: bool) -> None:
    """Jalon 1 : la boucle de jeu, le joueur se déplace à la main.
    Tant que le héros est vivant :
      - afficher la vue du héros (labyrinthe.decrire) ou, en mode lumiere, toute la carte (labyrinthe.afficher),
        puis le héros (print(heros)) ;
      - lire une touche : choisir("Déplacement (z/q/s/d), x pour quitter : ", list(DIRECTIONS) + ["x"]) ;
      - calculer la case de destination grâce à DIRECTIONS, puis appeler entrer_case() ;
      - si le héros est entré : il change de position ; si c'est la SORTIE -> VICTOIRE !
    Si le héros meurt : GAME OVER."""
    position = labyrinthe.get_depart()
    while heros.est_vivant():
        if lumiere:
            labyrinthe.afficher(position)
        else:
            labyrinthe.decrire(position)
        print(heros)
        touche = choisir("Déplacement (z/q/s/d), x pour quitter : ", list(DIRECTIONS) + ["x"])
        if touche == "x":
            print("Vous quittez le jeu.")
            return
        dl, dc = DIRECTIONS[touche][1:]
        nouvelle_position = (position[0] + dl, position[1] + dc)
        if entrer_case(heros, labyrinthe, nouvelle_position):
            position = nouvelle_position
            if labyrinthe.get_case(*position) == SORTIE:
                print("VICTOIRE !")
                return
        print("Game over !" if not heros.est_vivant() else "Vous êtes toujours vivant, mais vous n'avez pas trouvé la sortie...")
    # À COMPLÉTER


def main() -> None:
    print("=== L'Évasion du Donjon ===")
    mode = choisir(
        "1. Jouer   2. Jouer (mode lumiere)   3. Agent : plus court chemin   4. Agent : chemin sûr\n> ",
        ["1", "2", "3", "4"],
    )
    niveau = choisir("Niveau 1 ou 2 ? ", ["1", "2"])
    if niveau == "1":
        labyrinthe = Labyrinthe("niveaux/niveau1.txt")
    else:
        labyrinthe = Labyrinthe("niveaux/niveau2.txt")

    if mode in ("1", "2"):
        jouer(choisir_heros(), labyrinthe, lumiere=(mode == "2"))
    elif mode == "3":
        heros = Guerrier("Conan", 40, 6)
        agent = Agent(heros, labyrinthe)
        chemin = agent.plus_court_chemin()
        agent.suivre(chemin)
    elif mode == "4":
        heros = Guerrier("Conan", 40, 6)
        agent = Agent(heros, labyrinthe)
        a_eviter: list[tuple[int, int]] = []
        while True:
            chemin = agent.plus_court_chemin(a_eviter)
            if not chemin:
                print("Aucun chemin sûr trouvé ! Le héros reste à l'abri.")
                break
            if agent.pv_au_pire(chemin) > 0:
                agent.suivre(chemin)
                break
            print(f"Trop dangereux ! Chemin évité : {chemin}")
            a_eviter.extend(chemin[1:-1])

if __name__ == "__main__":
    main()
