# Journal d'utilisation de l'IA (prompt log) - L'Évasion du Donjon

Binôme : Christ TCHOMA (A) et Paul ROYER (B)
Outil(s) d'IA utilisé(s) : Gemini (dans le navigateur)
**AGENTS.md donné à l'IA (OBLIGATOIRE)** : consignes et contexte du projet fournis au fil de la conversation.

> Une entrée par échange **significatif** avec l'IA, écrite **au fil de l'eau** et committée avec le code
> concerné. Le plus important : ce que vous avez **gardé**, **rejeté**, **vérifié** et **appris**.
> Signalez aussi ce que vous avez codé **sans IA**.

---

## Entrée 1 - 2026-12-11 - Étape 1 : Classes de personnages (auteur : A)

- **Objectif** : Implémenter les classes `Personnage`, `Guerrier`, `Magicien`, `Archer` et `Monstre`.
- **Prompt** (copier le prompt exact) :
- **Résultat** : Création des classes mères et filles (`personnage.py`, `guerrier.py`, `magicien.py`, `archer.py`, `monstre.py`).
- **Gardé / rejeté** : [À compléter par Christ]
- **Vérifié** : Tests unitaires sur `Conan`, `Merlin`, `Robin` et le monstre dans `tests.py`.
- **Appris** : [À compléter par Christ]

---

## Entrée 2 - 2026-12-11 - Étape 2 : Classe Labyrinthe et tests (auteur : B)

- **Objectif** : Implémenter les méthodes de `labyrinthe.py` (`get_case`, `vider_case`, `decrire`, `afficher`) et diagnostiquer l'erreur `FileNotFoundError` lors du lancement de `tests.py`.
- **Prompt** (copier le prompt exact) : Aide-moi à implémenter les méthodes get_case, vider_case, decrire et afficher dans labyrinthe.py, puis à vérifier leur fonctionnement avec tests.py.
- **Résultat** : Identification du problème de dossiers imbriqués GitHub Desktop (`evasion-donjon\evasion-donjon`) expliquant pourquoi le terminal ne trouvait pas le dossier `niveaux/` et pourquoi les tests affichaient `KO` sur la copie squelette.
- **Gardé / rejeté** : Gardé la procédure pour ouvrir le terminal intégré au bon endroit (`Open in Integrated Terminal` / `exit`) et vérifier les fichiers avec `dir niveaux`.
- **Vérifié** : Vérification des chemins dans le terminal PowerShell (`dir niveaux` et exécution de `python tests.py`).
- **Appris** : Toujours vérifier le répertoire courant affiché dans le terminal avant d'exécuter un script Python qui charge des fichiers par chemin relatif.

---

## Entrée 3 - 2026-12-11 - Étape 3 : Entrée dans une case (auteur : A)

- **Objectif** : Implémenter la fonction `entrer_case()` dans `jeu.py`.
- **Prompt** (copier le prompt exact) :
- **Résultat** : [À compléter par Christ]
- **Gardé / rejeté** : [À compléter par Christ]
- **Vérifié** : [À compléter par Christ]
- **Appris** : [À compléter par Christ]

---

## Entrée 4 - 2026-12-15 - Étape 4 : Boucle de jeu dans main.py (auteur : B)

- **Objectif** : Compléter les fonctions `choisir_heros()` et `jouer()` dans `main.py` pour faire fonctionner le menu et la boucle de jeu du Jalon 1.
- **Prompt** (copier le prompt exact) : okk, bon jarrive pas  afaire les tests, je ne comprends pas ce problème. Il va falloir que je me resoud, mais pour le moment je vais avancer sur letape 4, mon coéquipier fait la 3
- **Résultat** : Validation de la logique de sélection du héros (`if/elif/else`) et de la boucle de jeu (`while heros.est_vivant()`), avec ajout de la ligne `print("GAME OVER !")` après la boucle.
- **Gardé / rejeté** : Gardé mon implémentation (`DIRECTIONS[touche][1:]`, `labyrinthe.get_case(*position)`) et ajouté `print("GAME OVER !")` en fin de fonction.
- **Vérifié** : Exécution de `python main.py` dans le terminal et test du menu (mode, niveau, héros).
- **Appris** : L'importance de bien gérer la sortie de boucle `while` lorsque la condition `heros.est_vivant()` devient `False`, et d'harmoniser la signature de `entrer_case` avec celle du coéquipier.

---

## Entrée 5 - 2026-12-15 - Correction du bug d'héritage dans archer.py (auteur : B)

- **Objectif** : Corriger l'erreur `AttributeError: 'Archer' object has no attribute '_pv'` apparue lors du test de `main.py` avec un Archer.
- **Prompt** (copier le prompt exact) : Je lui ai mis le message d'erreur après avoir lancer le programme
- **Résultat** : Identification de deux bugs dans `archer.py` : l'appel à `super().__init__(nom, pv)` manquant dans `__init__`, et `__str__` qui retournait un `int` (`self._fleches`) au lieu d'une chaîne formatée.
- **Gardé / rejeté** : Gardé la correction complète (`super().__init__(nom, pv)`, `self._fleches -= 1` factorisé et `return f"{super().__str__()} [{self._fleches} flèches]"`).
- **Vérifié** : Relance de `python main.py` en choisissant l'Archer : le jeu se lance et affiche le héros sans erreur.
- **Appris** : En Python, le `__init__` d'une sous-classe n'appelle pas automatiquement celui de la classe mère (`Personnage`), il faut impérativement appeler `super().__init__(...)`.

---

## Bilan du jalon 1 (fin du TD13-14)

- Ce que l'IA nous a fait gagner : Diagnostic rapide des erreurs de chemins d'accès liés aux dossiers imbriqués GitHub Desktop, validation pas à pas de `labyrinthe.py` et `main.py`, et correction immédiate du bug d'héritage dans `archer.py`.
- Ce qu'elle a mal fait / ce qu'on a dû corriger : Il a fallu vérifier manuellement la cohérence entre les deux dossiers imbriqués (`evasion-donjon\evasion-donjon`) et harmoniser les paramètres entre nos fichiers et ceux du coéquipier (`jeu.py`).


## Entrée 6 - 2026-12-18 - Étape 6 : Calcul du risque et évitement dans agent.py (auteur : B)

- **Objectif** : Implémenter `a_eviter` dans `construire_arbre()` et `plus_court_chemin()`, ainsi que `pertes_au_pire()` et `pv_au_pire()` dans `agent.py`.
- **Prompt** (copier le prompt exact) : okk on passe a l'etape 6 / comment j'exclus les cases de a_eviter
- **Résultat** : Code complet des 3 méthodes avec prise en compte de `a_eviter`, calcul du nombre de tours avec `math.ceil`, prise en compte de l'armure (`max(0, degats_max - armure)`) et simulation des potions (`+15` PV plafonnés à `pv_max`).
- **Gardé / rejeté** : Gardé la logique de `a_eviter` et des calculs au pire. Corrigé la boucle infinie due à l'oubli du passage de `a_eviter` à `construire_arbre(a_eviter)` et à la condition `and voisin not in a_eviter`.
- **Vérifié** : Lancement de `python main.py` (choix 4) : l'agent détecte et évite correctement la ligne droite avec les 4 Dragons sur le niveau 2.
- **Appris** : Dans un parcours en largeur (BFS), il suffit d'exclure une liste de cases (`voisin not in a_eviter`) pour les traiter exactement comme des murs.

---

## Entrée 7 - 2026-12-18 - Débogage de labyrinthe.py, noeud.py, monstre.py et inversion du chemin (auteur : B)

- **Objectif** : Résoudre les erreurs d'exécution lors du test du choix 4 (`TypeError`, `AttributeError`, `IndentationError`) et corriger le sens du chemin retourné.
- **Prompt** (copier le prompt exact) : [Messages d'erreur Python copiés-collés depuis le terminal] / voici mon message d'erreur comment le resoudre
- **Résultat** :
  - Complétion de `voisins()` dans `labyrinthe.py` et des méthodes de `Noeud` (`get_parent`, `get_enfants`, `ajouter_enfant`, `profondeur`) dans `noeud.py`.
  - Ajout de `super().__init__(nom, pv)` manquant dans `monstre.py` pour corriger `AttributeError: 'Monstre' object has no attribute '_pv'`.
  - Correction du sens du chemin dans `plus_court_chemin()` en remplaçant `append` par `chemin.insert(0, courant.get_position())`.
  - Correction des erreurs d'indentation dans `agent.py` et `labyrinthe.py`.
- **Gardé / rejeté** : Gardé l'ensemble des corrections.
- **Vérifié** : Test avec `python main.py` (choix 4, niveau 2) : Conan part bien de `(1, 1)` vers `(1, 21)`, évite les Dragons et atteint la sortie (`VICTOIRE !`).
- **Appris** : Remonter de parent en parent depuis la sortie construit le chemin à l'envers ; il faut insérer en début de liste (`insert(0, ...)`) pour partir du départ.

---

## Entrée 8 - 2026-12-18 - Finalisation de jeu.py (combat et entrer_case) (auteur : B)

- **Objectif** : Compléter `combat()` et `entrer_case()` dans `jeu.py` pour que les combats (avec calcul d'armure) et les potions soient bien appliqués pendant le déplacement.
- **Prompt** (copier le prompt exact) : Aide moi à faire le code dans jeu [suivi du squelette de jeu.py]
- **Résultat** : Implémentation complète de `combat()` (tour par tour, affichage du blocage d'armure pour un `Guerrier`) et de `entrer_case()` (gestion des murs, des monstres dans `BESTIAIRE` et des potions `+15` PV).
- **Gardé / rejeté** : Gardé la structure respectant exactement les docstrings de `jeu.py`.
- **Vérifié** : Test des choix 3 et 4 sur le niveau 2 via `python main.py` : les combats s'affichent et Conan perd bien des PV contre les Gobelins tout en gagnant par le chemin sûr.
- **Appris** : Toujours vérifier que les règles du jeu (`entrer_case` / `combat`) sont bien actives, sinon l'agent peut arriver à la sortie avec `40/40 PV` sans que les combats ne se déclenchent réellement.

---

## Bilan du jalon 2 (fin du TD15-16)

- **Ce que l'IA nous a fait gagner** : Implémentation rapide de la logique BFS avec évitement (`a_eviter`), diagnostic immédiat des erreurs `TypeError`/`AttributeError` (méthodes vides, `super().__init__` manquant dans `monstre.py`), correction du sens du chemin (`insert(0, ...)`) et finalisation de `jeu.py`.
- **Ce qu'elle a mal fait / ce qu'on a dû corriger** : Des erreurs d'indentation ont dû être corrigées manuellement lors du copier-coller, et nous avons dû vérifier le comportement réel en jeu (chemin à l'envers puis Conan arrivant avec 40/40 PV car `jeu.py` n'était pas encore complété) avant de valider.
