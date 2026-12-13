#Assignment 2
#Create

from eight_queen_fitness import fitness
from Genetic import Genetic_Algorthim
import matplotlib.pyplot as plt
import random
import numpy as np 
''' if you want to run the program for under a 1 minute use the following seeds:
    162;127. 
    162 is 45 to 55 seconds
    127 is 80 to 90 seconds
    These are known time
'''
bad_term = "There was an issue with the board"
i = 0
used_seeds = []
seed = 162   
used_seeds.append(seed)

size = 50
limit = 160
j =0 
np.random.seed(seed)
board = [np.random.randint(0,8,8) for _ in range(size)]

ga1 = Genetic_Algorthim(seed,board,size,limit)
print("Done")
size = 100 
limit = 30 
np.random.seed(seed)

board = [np.random.randint(0,8,8) for _ in range(size)]
ga2 = Genetic_Algorthim(seed,board,size,limit)

size = 200 
limit = 30 
np.random.seed(seed)

board = [np.random.randint(0,8,8) for _ in range(size)]
ga3 = Genetic_Algorthim(seed,board,size,limit)
print("Done")
size = 500 
limit = 10 
np.random.seed(seed)

board = [np.random.randint(0,8,8) for _ in range(size)]
ga4 = Genetic_Algorthim(seed,board,size,limit)

gas = [ga1,ga2,ga3,ga4]
     

 

def graph_all(gas):
    print("50")
    print(ga1)
    print("="*30)
    print("100")
    print(ga2)
    print("="*30)
    print("200")
    print(ga3)
    print("="*30)
    print("500")
    print(ga4)
    print("="*30)
    
    fig, axes = plt.subplots(2,2,figsize=(12,10))
    axes = axes.flatten()
    i = 0
    for ga in gas:
        fs = ga.get_fitness_info()
        cur_size = ga.get_size()
        ax = axes[i]
        maxes = [score[0] for score in fs]
        avges = [score[1] for score in fs]
        mines = [score[2] for score in fs]
        gens = range(len(maxes))
        ax.plot(gens,maxes,color='orange',label='Max Scores')
        ax.plot(gens,avges,color='black',linestyle='--',label='Avg Scores')
        ax.plot(gens,mines,color='blue',label='Min Scores')
        ax.set_title(f"{cur_size} size Info")
        ax.set_xlabel('Generation')
        ax.set_ylabel('Fitness')
        ax.legend()
        ax.grid(True)
        i+=1
    plt.tight_layout()
    plt.show()

    '''

            max_elements = [score[0] for score in self.fitness_scores]
        min_elements = [score[2] for score in self.fitness_scores]
        avg_elements = [score[1] for score in self.fitness_scores]
        generations = list(range(len(max_elements)))
        plt.figure(figsize=(10,6))
        plt.plot(generations,max_elements,color='orange',label='Max Fitness')
        plt.plot(generations,avg_elements,color='black', linestyle='--',label='Average Fitness')
        plt.plot(generations,min_elements,color='blue',label='Min Fitness')
        plt.title(f"{self.size} pop Fitness Info")
        plt.xlabel("Generation")
        plt.ylabel("Fitness Score")
        plt.legend()
        plt.grid(True)
        plt.show()
        '''
#print(pops)t w
graph_all(gas)

'''

pop 50
Seed  Gen   time 
   0  x<29 7.50 seconds


'''