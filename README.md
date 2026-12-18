# L'Évasion du Donjon

Projet de Christ TCHOMA(A) et Paul ROYER(B) - TD13-16 Structures de données & Algorithmique, EIGSI

## Le jeu

Le joueur incarne un héros (Guerrier, Archer ou Magicien) chargé de s'échapper d'un labyrinthe infesté de monstres et rempli de potions ou d'obstacles jusqu'à atteindre la sortie (`S`). Le jeu propose un mode classique (description locale de la case) et un mode lumière (affichage complet de la carte). À terme (Jalon 2), un agent autonome utilisera des structures d'arbres et de graphes pour trouver automatiquement le plus court chemin ou le chemin le plus sûr.

## Installation

    python -m venv .venv
    .venv\Scripts\activate
    python -m pip install -r requirements.txt

## Lancer le jeu

    python main.py

## Commandes

z (nord), q (ouest), s (sud), d (est), x (quitter)

## Organisation du code

- `personnage.py` : classe mère `Personnage` (nom, PV, PV max, méthodes de base et `est_vivant()`).
- `guerrier.py` : sous-classe `Guerrier` (attaque physique).
- `archer.py` : sous-classe `Archer` (tir à l'arc selon la dextérité et le nombre de flèches, sinon coup de dague).
- `magicien.py` : sous-classe `Magicien` (attaques magiques).
- `monstre.py` : classe des monstres rencontrés dans le donjon.
- `labyrinthe.py` : chargement de la carte depuis un fichier texte, gestion des cases (`get_case`, `vider_case`), description locale (`decrire`) et affichage complet (`afficher`).
- `jeu.py` : logique des déplacements et des interactions lors de l'entrée dans une case (`entrer_case`).
- `main.py` : point d'entrée du jeu (menu principal, choix du mode/niveau/héros et boucle de jeu).
- `noeud.py` : (Jalon 2) structure de nœud pour l'arbre d'exploration.
- `agent.py` : (Jalon 2) agent autonome calculant le plus court chemin et les pertes au pire.
- `tests.py` : tests unitaires et vérifications des différents jalons.
- `niveaux/` : fichiers texte des cartes (`niveau1.txt`, `niveau2.txt`).
