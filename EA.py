"""
Résolution du TSP : Algorithme génétique
"""
import random as rd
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
    print(f'Coordonnées ville {i} : ({X[i]};{Y[i]}) ')

distances = np.zeros((NOMBRE_VILLES, NOMBRE_VILLES))
for ville in range(NOMBRE_VILLES):
    villes = [ i for i in range(NOMBRE_VILLES) if not i == ville ]
    for vers_la_ville in villes:
        distances[ville][vers_la_ville] = np.sqrt((X[vers_la_ville]-X[ville])**2 + (Y[vers_la_ville]-Y[ville])**2)
        distances[vers_la_ville][ville] =distances[ville][vers_la_ville]
print('voici la matrice des distances entres les villes \n',distances)

#Parametres de l'algorithme génétique
TAUX_CROISEMENT = 0.8
TAUX_MUTATION = 0.2
NOMBRE_GENERATIONS = 5000

# Créer la population initiale
solutions_par_pop = 8 #la taille de la population 
population_initiale = np.array([np.random.permutation(range(NOMBRE_VILLES)) for _ in range(solutions_par_pop)])
print(f'Population Initiale: \n{population_initiale}')
print(f'Population Initiale shape: \n{population_initiale.shape}')

def cal_distances(individu,distances,NOMBRE_VILLES):
    eval_distance=0
    for i in range (len(individu)):
        origine,destination=individu[i],individu[(i+1)%NOMBRE_VILLES]
        eval_distance+=distances[origine][destination]
    return eval_distance

def cal_fitness(population, distances):
    fitness = np.empty(population.shape[0])

    for i in range(population.shape[0]):
        fitness[i] = cal_distances(population[i], distances, population.shape[1])
    
    return fitness

def selection(population, nbr_parents, fitness):
    fitness = list(fitness)
    parents = np.empty((nbr_parents, population.shape[1]))
    for i in range(nbr_parents):
        indice_min_fitness = np.where(fitness == np.min(fitness))
        #print(f'indice min fitness: {indice_min_fitness}')
        parents[i,:] = population[indice_min_fitness[0][0], :]
        fitness[indice_min_fitness[0][0]] = 999999
        #print(f'fitness apres màj: {fitness}')
        
    return parents

def selection_best(population, nbr_parents, fitness):
    indices = np.argsort(fitness)
    parents = [population[i] for i in indices]

    return np.array(parents[:nbr_parents])

def correction_individu(individu):
    """
    Fonction pour corriger les doublons dans une solution générée après le croisement.
    """
    # Créer un ensemble pour suivre les villes déjà présentes dans la solution
    villes_presentes = set()

    # Liste pour stocker la solution corrigée
    solution_corrigee = []

    for ville in individu:
        # Si la ville n'est pas encore présente, l'ajouter à la solution corrigée et à l'ensemble
        if ville not in villes_presentes:
            solution_corrigee.append(ville)
            villes_presentes.add(ville)
  
    # Ajouter les villes manquantes à la solution corrigée dans l'ordre d'apparition
    for ville in range(NOMBRE_VILLES):
        if ville not in villes_presentes:
            solution_corrigee.append(ville)

    return np.array(solution_corrigee)


def croisement_cyclique(parents, nbr_enfants):
    enfants = np.empty((nbr_enfants, parents.shape[1]))

    i = 0
    while i < nbr_enfants:
        indice_parent1 = i % parents.shape[0]
        indice_parent2 = (i + 1) % parents.shape[0]
        
        if rd.random() > TAUX_CROISEMENT:
            continue
        
        parent1 = parents[indice_parent1]
        parent2 = parents[indice_parent2]
        enfant = np.empty(parents.shape[1])
        
        # Initialiser l'enfant avec des marqueurs pour les positions non assignées
        enfant.fill(-1)
        
        # Trouver un cycle pour les transferts de gènes
        index = 0
        while enfant[index] == -1:
            enfant[index] = parent1[index]
            index = np.where(parent2 == parent1[index])[0][0]
        
        # Remplir les positions restantes avec le second parent
        for j in range(enfants.shape[1]):
            if enfant[j] == -1:
                enfant[j] = parent2[j]
        
        # Appliquer une correction pour éviter les doublons si nécessaire
        enfant = correction_individu(enfant)
        
        enfants[i] = enfant
        i += 1

    return enfants


def croisement_uniforme(parents, nbr_enfants):
    enfants = np.empty((nbr_enfants, parents.shape[1]))
    i = 0
    while (i < nbr_enfants):
        #indice_parent1, indice_parent2 = rd.sample(range(parents.shape[0]), k=2)
        #print(f'parent1: {parents[indice_parent1]}\n parents2 : {parents[indice_parent2]}')
        indice_parent1 = i%parents.shape[0]
        indice_parent2 = (i+1)%parents.shape[0]

        x = rd.random()
        if (x > TAUX_CROISEMENT): 
            continue
        for j in range(parents.shape[1]):
            if rd.randint(0, 1) == 0:  # like "Heads or tails?"
                enfants[i][j] = parents[indice_parent1][j]
            else:
                enfants[i][j] = parents[indice_parent2][j]

        #Correction de l'enfant pour éviter les doublons 
        enfants[i] = correction_individu(enfants[i])

        i+=1

    return enfants

def mutation(enfants):
    mutants = np.empty((enfants.shape))

    for i in range(enfants.shape[0]):
        mutants[i,:] = enfants[i,:]
        if rd.random() < TAUX_MUTATION:
            point_mutation1, point_mutation2 = rd.sample(range(enfants.shape[1]), 2)
            mutants[i][point_mutation1], mutants[i][point_mutation2] = enfants[i][point_mutation2], enfants[i][point_mutation1]
    
    return mutants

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
    #Visualisation de l'evolution de la fitness
    historique_fitness_moyenne = [np.mean(fitness) for fitness in historique_fitness]
    historique_fitness_min = [np.min(fitness) for fitness in historique_fitness]
    plt.plot(list(range(NOMBRE_GENERATIONS)), historique_fitness_moyenne, label='Valeurs moyennes')
    plt.plot(list(range(NOMBRE_GENERATIONS)), historique_fitness_min, label='Valeur minimale')
    plt.legend()
    plt.title('Evolution de la Fitness à travers les générations')
    plt.xlabel('Générations')
    plt.ylabel('Fitness')
    plt.show()



def algo_genetique(population, distances, nbr_generations):
    sol_opt, historique_fitness = [], []
    nbr_parents = population.shape[0]//2
    nbr_enfants = population.shape[0] - nbr_parents
    print(f'Fitness de la première génération: \n{cal_fitness(population, distances)}\n')

    for _ in range(nbr_generations):
        fitness = cal_fitness(population, distances)
        historique_fitness.append(fitness)
        parents = selection_best(population, nbr_parents, fitness)
        #print(f'Parents : \n{parents}\n')

        enfants = croisement_cyclique(parents, nbr_enfants)
        #enfants = croisement_uniforme(parents, nbr_enfants)
        mutants = mutation(enfants)
        population[0:parents.shape[0], :] = parents
        population[parents.shape[0]:, :] = mutants

    print(f'Voici la dernière génération de la population: \n{population}\n')
    fitness_derniere_generation = cal_fitness(population, distances)      
    print(f'Fitness de la dernière génération: \n{fitness_derniere_generation}\n')

    min_fitness = np.where(fitness_derniere_generation == np.min(fitness_derniere_generation))
    sol_opt.append(population[min_fitness[0][0],:])
    print(f'Solution optimale: \n{sol_opt[0]}\n')
    print(f'Solution optimale : {sol_opt[0]},\n et son coût : {fitness_derniere_generation[min_fitness[0][0]]}')

    return sol_opt[0], historique_fitness

    
    
start = time()
sol_opt, historique_fitness = algo_genetique(population_initiale, distances, NOMBRE_GENERATIONS)
end = time()
print(f'avec un temps de {end-start}')

affichage_solution(sol_opt)
affichage_fitness(historique_fitness)



