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

## Résultats

Les trois méthodes sont comparées sur une même instance de 100 villes, dont la tournée optimale, calculée par une méthode exacte, a un coût de **8 185**.

| Méthode | Coût moyen | Min – max | Écart moyen à l'optimum | Temps de calcul |
|---|---:|---:|---:|---:|
| **Recuit simulé (2-opt)** | **8 901** | 8 737 – 9 027 | **+9 %** | environ 4 s |
| Colonie de fourmis | 9 681 | 9 464 – 9 848 | +18 % | environ 53 s |
| Algorithme génétique | 18 767 | 18 102 – 19 916 | +129 % | environ 3 s |

*Coûts sur 5 exécutions (graines 0 à 4). Les temps dépendent de la machine.*

### Tournées obtenues

![Tournées trouvées par le recuit simulé, la colonie de fourmis et l'algorithme génétique](images/tournees.png)

### Convergence

![Meilleur coût trouvé en fonction du nombre de tournées évaluées](images/convergence.png)

*Les deux figures montrent les exécutions des notebooks (graine 42).*

### Analyse

- **Recuit simulé** : le meilleur compromis. Le mouvement 2-opt supprime efficacement les croisements, pour quelques secondes de calcul.
- **Colonie de fourmis** : elle trouve de bonnes tournées en évaluant peu de solutions, car la distance guide la construction. Chaque tournée est en revanche coûteuse à construire, puis les progrès ralentissent.
- **Algorithme génétique** : rapide, mais loin de l'optimum. La population est petite (8 individus) et la mutation, qui échange deux villes, corrige mal les croisements. Une population plus grande et une mutation 2-opt sont des pistes d'amélioration.

## Utilisation

```bash
git clone https://github.com/JQnicoKA/TSP.git
cd TSP
pip install -r requirements.txt
jupyter notebook
```

Chaque notebook est indépendant. L'instance est téléchargée automatiquement : une connexion internet est nécessaire.
