"""
Résolution du TSP : ACO
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from time import time

#Lecture de l'instance sauvegardée
instance = pd.read_csv('https://raw.githubusercontent.com/JQnicoKA/data/main/TSP_villes_100.csv')
X, Y = instance['X'].to_numpy(), instance['Y'].to_numpy()
NOMBRE_VILLES = X.shape[0]
MAX_DISTANCE=2000

for i in range(NOMBRE_VILLES):
    print(f'Coordonées ville {i} : ({X[i]};{Y[i]}) ')

#Creation de la matrice des distances
distances = np.zeros((NOMBRE_VILLES, NOMBRE_VILLES))
for ville in range(NOMBRE_VILLES):
    villes = [ i for i in range(NOMBRE_VILLES) if not i == ville ]
    for vers_la_ville in villes:
        distances[ville][vers_la_ville] = np.sqrt((X[vers_la_ville]-X[ville])**2 + (Y[vers_la_ville]-Y[ville])**2)
        distances[vers_la_ville][ville] =distances[ville][vers_la_ville]

        # Vérification car si distance == 0 entre deux villes ça va faire des problèmes
        if distances[ville][vers_la_ville] == 0:
            raise ValueError(f"Distance zéro entre {ville} et {vers_la_ville}, vérifie les données.")

print('voici la matrice des distances entres les villes: \n',distances)



# Paramètres de l'algorithme colonies de fourmis
NOMBRE_FOURMIS = 10 #NOMBRE_VILLES
TAUX_EVAPORATION = 0.5
ALPHA = 1.0
BETA = 1.5
Q = 100
NOMBRE_ITERATIONS = 1000
PHEROMONE_MIN = 0.001  # Valeur minimale des phéromones sur les chemins, utile pour des problèmes complexes ou
                       # après beaucoup d'itérations, les phéromones tendent trop vers 0 et posent des soucis


def cal_distance(solution,distances):
    if(solution):
        eval_distance=0
        for i in range(len(solution)-1):
            origine,destination=solution[i],solution[(i+1)%NOMBRE_VILLES]
            eval_distance+=distances[origine][destination]
        return eval_distance
    else: return float('inf')

#Choix de la prochaine ville en utilisant la probabilité basée sur les phéromones et les distances.
def choisir_ville(ant, villes_non_visitees, pheromones, distances, alpha, beta):
    probabilites = np.zeros(len(villes_non_visitees))

    # if not np.all(np.isfinite(probabilites)):
    #     raise ValueError("Probabilités contiennent NaN ou infini.")
    # if np.sum(probabilites) == 0:
    #     probabilites += 1.0 / len(probabilites)  # Éviter division par zéro en ajoutant une petite quantité
    # probabilites /= np.sum(probabilites)  # Normaliser pour assurer la somme de 1


    somme = 0.0
    for ville in villes_non_visitees:
        somme += (pheromones[ant][ville] ** alpha) * ((1.0 / distances[ant][ville]) ** beta)

    # Vérification pour éviter une division par 0
    if somme == 0:
        raise ValueError("Somme des probabilités est zéro, vérifie les phéromones et distances.")

    for i, ville in enumerate(villes_non_visitees):
        proba = (pheromones[ant][ville] ** alpha) * ((1.0 / distances[ant][ville]) ** beta) / somme
        probabilites[i] = proba

    # Choix de la prochaine ville basé sur les probabilités calculées
    prochaine_ville = np.random.choice(villes_non_visitees, p=probabilites)

    return prochaine_ville




def affichage_solution(min_sol):

    # Visualisation des points
    plt.scatter(X, Y, c='blue', marker='o')
    plt.title('Villes et Tournée trouvée')
    plt.xlabel('X')
    plt.ylabel('Y')

    # Ajout des indices de ville à côté de chaque point
    for i, (x, y) in enumerate(zip(X, Y)):
        plt.text(x, y, str(i), fontsize=12, ha='right', va='bottom')

    # Ajout de la tournée
    for i in range(NOMBRE_VILLES - 1):
        plt.plot([X[min_sol[i]], X[min_sol[i+1]]], [Y[min_sol[i]], Y[min_sol[i+1]]], 'k-')
    plt.plot([X[min_sol[-1]], X[min_sol[0]]], [Y[min_sol[-1]], Y[min_sol[0]]], 'k-')

    plt.show()

def affichage_fitness(historique_fitness):
    # Affichage de l'historique des meilleures solutions
    liste_fitness_min = [np.min(fitness) for fitness in historique_fitness]
    plt.plot(list(range(NOMBRE_ITERATIONS)), liste_fitness_min)
    plt.title('Evolution de la fitness en fonction du nombre de cycles')
    plt.xlabel('Cycle')
    plt.ylabel('Couts')
    plt.show()


def update_pheromones(matrices_pheromones, delta_pheromones, taux_evaporation, pheromone_min):
    # Appliquer l'évaporation
    matrices_pheromones *= (1 - taux_evaporation)
    
    # Ajouter les nouvelles phéromones
    matrices_pheromones += delta_pheromones
    
    # Assurer un minimum de phéromones sur tous les chemins
    matrices_pheromones = np.maximum(matrices_pheromones, pheromone_min)
    
    return matrices_pheromones


def ant_colony():
    #Initialisation de la matrice phéromones
    matrices_pheromones = np.ones((NOMBRE_VILLES, NOMBRE_VILLES))

    historique_couts = []
    meilleure_solution = None   #Pour garder la meilleur solution 

    for cycle in range(NOMBRE_ITERATIONS):

        # Stocker temporairement les pheromones déposés par chaque fourmis
        delta_pheromones = np.zeros((NOMBRE_VILLES, NOMBRE_VILLES))

        #Pour garder trace du meilleur cout de chaque cycle
        meilleur_cout = float('inf')

        for fourmi in range(NOMBRE_FOURMIS):

            #mémoire des villes déjà visitées par la fourmi
            memoire = [] 

            #Choisir aléatoirement une ville de départ
            debut = np.random.randint(0,NOMBRE_VILLES)
            memoire.append(debut)

            while(len(memoire) < NOMBRE_VILLES):
                ville_actuelle = memoire[-1]
                villes_non_visitees = [ville for ville in range(NOMBRE_VILLES) if ville not in memoire]
                prochaine_ville = choisir_ville(ville_actuelle, villes_non_visitees, matrices_pheromones, distances, ALPHA, BETA)
                memoire.append(prochaine_ville)
            
            memoire.append(debut)

            #Longueur (fitness) du tour réalisé par la fourmi
            L = cal_distance(memoire, distances)

            #Choix de la meilleur solution parmi les fourmis
            if(L < meilleur_cout):
                meilleur_cout = L

            #Choix de la meilleur solution de tous les cycles
            if(meilleur_cout < cal_distance(meilleure_solution, distances)):
                meilleure_solution = memoire
            
            # Sauvegarde de la quantité de phéromones deposée sur chaque chemin dans une matrice temporaires    
            for i in range(len(memoire)):
                origine, destination = memoire[i], memoire[(i+1)%NOMBRE_VILLES]
                delta_pheromones[origine][destination] += Q/L
                delta_pheromones[destination][origine] += Q/L

        # Mise a jour des phéromones
        matrices_pheromones = update_pheromones(matrices_pheromones, delta_pheromones, TAUX_EVAPORATION, PHEROMONE_MIN)

        # Historique des meilleures solutions
        historique_couts.append(meilleur_cout)

        print(f'Cycle #{cycle}, la meilleure solution : {meilleure_solution},\n et son coût : {cal_distance(meilleure_solution, distances)}')

    return meilleure_solution, historique_couts

start = time()
meilleure_solution, historique_couts = ant_colony()
end = time()

print(f'\n**La meilleure solution : {meilleure_solution},\n et son coût : {cal_distance(meilleure_solution, distances)}, avec un temps de {end-start}')
affichage_solution(meilleure_solution)
affichage_fitness(historique_couts)
print("Done")


