"""
Résolution du TSP : Recuit simulé
"""
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from time import time

#Lecture de l'instance sauvegardée
instance = pd.read_csv('https://raw.githubusercontent.com/JQnicoKA/data/main/TSP_villes_100.csv')
X, Y = instance['X'].to_numpy(), instance['Y'].to_numpy()
NOMBRE_VILLES = X.shape[0]
MAX_DISTANCE=2000

#Parametres de l'algorithme
NOMBRE_ITERATION = 1000

for i in range(NOMBRE_VILLES):
    print(f'Coordonées ville {i} : ({X[i]};{Y[i]}) ')

distances = np.zeros((NOMBRE_VILLES, NOMBRE_VILLES))
for ville in range(NOMBRE_VILLES):
    villes = [ i for i in range(NOMBRE_VILLES) if not i == ville ]
    for vers_la_ville in villes:
        distances[ville][vers_la_ville] = np.sqrt((X[vers_la_ville]-X[ville])**2 
                                                  +                              
                                                  (Y[vers_la_ville]-Y[ville])**2)
        distances[vers_la_ville][ville] =distances[ville][vers_la_ville]
print('voici la matrice des distances entres les villes \n',distances)


def cal_distance(solution,distances,NOMBRE_VILLES):
    eval_distance=0
    for i in range (len(solution)):
        origine,destination=solution[i],solution[(i+1)%NOMBRE_VILLES]
        eval_distance+=distances[origine][destination]
    return eval_distance


def voisinage(solution,NOMBRE_VILLES):
    echange=random.sample(range(NOMBRE_VILLES),2)
    sol_voisine=solution
    (sol_voisine[echange[0]],sol_voisine[echange[1]])=(sol_voisine[echange[1]],sol_voisine[echange[0]])
    return sol_voisine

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

def affichage_cout(historique_cout):
    # Visualisation de l'évolution du coût
    plt.plot(historique_cout)
    plt.title('Evolution du coût de la solution')
    plt.xlabel('Nombre d\'itérations')
    plt.ylabel('Coût')
    plt.show()


def recuit_simule():    
    solution=random.sample(range(NOMBRE_VILLES),NOMBRE_VILLES)
    cout0=cal_distance(solution,distances,NOMBRE_VILLES)
    T=100
    facteur=0.99
    min_sol=solution
    cout_min_sol=cout0
    historique_cout = []
    for i in range(NOMBRE_ITERATION):
        print('la ',i,'eme solution = ',solution,' donne la distance totale= ',cout0,' la temperature actuelle =',T)
        T=T*facteur

        #Afin de garder l'historique des couts
        historique_cout.append(cout0)

        for _ in range(50):
            nouv_sol=voisinage(solution*1,NOMBRE_VILLES)
            cout1=cal_distance(nouv_sol,distances,NOMBRE_VILLES)

            if cout1<cout0:
                cout0=cout1
                solution=nouv_sol
                if cout1<cout_min_sol:
                    cout_min_sol=cout1
                    min_sol=solution
            else:
                x=np.random.uniform()
                if x<np.exp((cout0-cout1)/T):
                    cout0=cout1
                    solution=nouv_sol
    
    return min_sol, historique_cout

start = time()
min_sol, historique_cout = recuit_simule()
end = time()
print(f'voici la solution retenue {min_sol} et son coût {cal_distance(min_sol,distances,NOMBRE_VILLES)}, avec un temps de {end-start}')
affichage_solution(min_sol)
affichage_cout(historique_cout)