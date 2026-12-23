# Problème du voyageur de commerce (TSP)

Résolution du problème du voyageur de commerce avec trois métaheuristiques, codées en Python : le recuit simulé, un algorithme génétique et une colonie de fourmis.

## Le problème

Un voyageur doit visiter un ensemble de villes une seule fois chacune, puis revenir à son point de départ, en parcourant la plus petite distance possible.

Ce problème est NP-difficile : le nombre de tournées possibles explose avec le nombre de villes, ce qui rend la recherche exhaustive impraticable sur les grandes instances. Les métaheuristiques permettent d'obtenir de bonnes solutions en un temps raisonnable, sans garantie d'optimalité.

## Contenu

| Fichier | Description |
|---|---|
| [`01_recuit_simule.ipynb`](01_recuit_simule.ipynb) | Recuit simulé |
| [`02_algorithme_genetique.ipynb`](02_algorithme_genetique.ipynb) | Algorithme génétique |
| [`03_colonie_de_fourmis.ipynb`](03_colonie_de_fourmis.ipynb) | Colonie de fourmis (ACO) |
| [`Rapport_projet.pdf`](Rapport_projet.pdf) | Rapport : réglage des paramètres et comparaison des méthodes |

## Résultats

Résultats sur une instance de 100 villes :

| Méthode | Coût (notebook) | Coût moyen (5 graines) | Temps de calcul |
|---|---:|---:|---:|
| Recuit simulé (2-opt) | 9 198 | 8 901 | environ 4 s |
| Colonie de fourmis | 9 807 | 9 681 | environ 53 s |
| Algorithme génétique | 18 956 | 18 767 | environ 3 s |

La colonne « notebook » correspond à l'exécution visible dans chaque notebook (graine 42). La moyenne porte sur les graines 0 à 4.

Le recuit simulé donne ici les meilleures tournées, pour un temps de calcul bien inférieur à celui de la colonie de fourmis. L'algorithme génétique est rapide, mais nettement moins performant avec ces paramètres.

Les temps dépendent de la machine.

### Différences avec le rapport

Le rapport décrit la première version du projet, où la colonie de fourmis donnait les meilleurs résultats. Depuis, le code a évolué :

- **recuit simulé** : le voisinage inverse un tronçon de la tournée (2-opt) au lieu d'échanger deux villes ;
- **algorithme génétique** : le taux de croisement est réellement pris en compte. Il était sans effet auparavant, donc l'analyse de ce paramètre dans le rapport n'est plus valable ;
- **colonie de fourmis** : le premier trajet de chaque fourmi ne reçoit plus deux fois des phéromones.

Les coûts du rapport ont aussi été obtenus sur d'autres instances et ne sont pas comparables à ceux ci-dessus.

## Utilisation

```bash
git clone https://github.com/JQnicoKA/TSP.git
cd TSP
pip install -r requirements.txt
jupyter notebook
```

Chaque notebook est indépendant. L'instance est téléchargée automatiquement : une connexion internet est nécessaire.
