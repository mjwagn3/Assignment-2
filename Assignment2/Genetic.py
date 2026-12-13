#Created by Michael Wagner
#Created on 9/22/2026
#IT 340

from eight_queen_fitness import fitness
import numpy as np
import matplotlib.pyplot as plt
import random
#this is the class the will preform the calculation to the 8 queen problem
class Genetic_Algorthim:
    #constructor for the class; takes the seed for the random; the random population sample; size of the board; how many generations to limit
    def __init__(self, seed, pop, size,limit):
        #sets the seed for np.random and random 
        self.setseed(seed)
        #holds the gens and population,  
        self.generation_info = []
        #holds the fitness score info, (max,average,min) from each generation
        self.fitness_scores = []
        self.size = size

        self.parent_child_info = []
     
        self.dont_set_path = True
        best_child = self.genetic(pop,size,limit)
        self.history = []
        self.path = []
        
        if not self.dont_set_path:
            self.generate_path()
    #this puts the board in a tostring fashion
    def __str__(self):
        txt = "Board info:\n"
        if not self.dont_set_path:
            for board,generation,mut in self.path:
                board= board.tolist()
                txt += f"Gen {generation+1:3d} || Board: {board} || Mutated {mut}\n"
        else:
            txt += "There was an issue with the board\n"
        return txt
    #gets the size
    def get_size(self):
        return self.size
    #gets the fitness score
    def get_fitness_info(self):
        return self.fitness_scores
    #generations a single graph
    def graph_info(self):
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
          
    #calculates translates the info from the generation in and the parent child info, and gets the ancestor trace from the first instance of finding a board of a fitness score of 28
    def generate_path(self):
    # Find generation containing the best child
        gidx = -1
        ridx = -1
        #gets the best genration index, and the best row index
        for idx, (boards, best_row) in enumerate(self.generation_info):
            if best_row != -1:
                gidx = idx
                ridx = best_row
                break

        # Build zipped history
        history = list(zip(self.generation_info, self.parent_child_info))

        childs = []
        muts = []
        gens_num = []

        # Start tracing from the row where best child was found
        cr = ridx

        for g in range(gidx,-1,-1):
            boards, best_row = history[g][0]
            parent_list = history[g][1]

        # child board at this generation
            childs.append(boards[cr])

        # mutation flag
            if g == 0:
                muts.append(None)  # generation 0 has no parents
            else:
                muts.append(parent_list[cr][3])

            gens_num.append(g)

        # update row for next generation (trace parent xidx)
            if g > 0:
                cr = parent_list[cr][0]
       
        self.path = list(zip(childs, gens_num, muts))

    def setseed(self, seed_num):
        np.random.seed(seed_num)
        random.seed(seed_num)
    #this preforms the ga for the 8 queens problem, takes the intital board, size, and the limit
    def genetic(self, pop, size, limit):
        best_child = None
        gen = 0
        found_best = False

        # Store generation 0
        self.generation_info.append((pop, -1))
        self.parent_child_info.append([])

        while True:
            new_pop = np.empty((0, 8), dtype=int)
            cur_parent_child = []   # store parent/child info for this generation
            best_generation_row = -1
            total_score = 0 
            max_score = 0 
            min_score = 0
            fs = []
            if gen // size > limit:
                self.dont_set_path = True
                return None

            i = 0
            while len(new_pop) != len(pop):

                # pick parents
                x_info, y_info = self.random_parents(pop)
                x, xidx = x_info
                y, yidx = y_info

                # dominance
                d = 1 if fitness(x) >= fitness(y) else 0

                # reproduce
                child = self.reproduce(x, y, d)
                score = fitness(child)

                # check best
                if score == 28 and not found_best:
                    best_child = child
                    found_best = True
                    best_generation_row = i

                # mutation
                mut = False
                if random.random() > 0.75:
                    mut = True
                    child = self.mutate(child)
                    score = fitness(child)

                    if score == 28 and not found_best:
                        best_child = child
                        found_best = True
                        best_generation_row = i

                # store parent-child info
                cur_parent_child.append((xidx, yidx, d, mut))

                # add child to new population
                fs.append(score)
                new_pop = np.vstack([new_pop, child])
                gen += 1
                i += 1

            # store generation boards + best row
            self.generation_info.append((new_pop, best_generation_row))

            #this calcuates the average score from the new board
            avg_score = float(np.mean(fs))
            #this calculate the min score from the new board
            min_score = float(np.min(fs))
            #this calculate the max score from the new board
            max_score = float(np.max(fs))
            score_info = (max_score,avg_score,min_score)
            self.fitness_scores.append(score_info)
            # store parent-child info for this generation
            self.parent_child_info.append(cur_parent_child)

            # move to next generation
            pop = new_pop

            if found_best:
                self.dont_set_path = False
                return best_child
    #mutates a child
    #since the number of spots can be random, it will go through each spot and 50% will switch the elements at an index, and return the mutated child
    def mutate(self, child):
        i = 0
        stop = random.randint(1, 8)

        while i < stop:
            if random.random() > 0.50:
                ai = random.randint(0, 7)
                bi = i
                a = child[ai]
                b = child[bi]
                child[ai] = b
                child[bi] = a
            i += 1

        return child
    #repoduces, if dominate is 1, then the dominate pthe dominate parent is x else it is y, 
    #then it will random pick spots, for crossing,  
    def reproduce(self, x, y, dominate):
        if dominate:
            rand_spots = np.random.rand(len(x)) < 0.75
        else:
            rand_spots = np.random.rand(len(y)) < 0.75
        return np.where(rand_spots, x, y)
    #when given an array of fitness scores representing a board, for the first best score and second best first_best_score
    #return a tuple, of 2 elements, where each element is a tuple hold best_score, the starting index, and the ending index 
    #if all the elements are for instance 27,. it just returns (first_best, first_best)
    def find_best_scores(self, fs_sorted):
        first_best_start_index = 0
        first_best_end_index = 0
        first_best_score = fs_sorted[0]

        second_best_start_index = 0
        second_best_end_index = 0
        second_best_score = 0

        i = 1
        size = len(fs_sorted)

        while i < size and fs_sorted[i] == first_best_score:
            i += 1

        first_best_end_index = i - 1

        if i == size:
            first_best_score_tuple = (first_best_score, first_best_start_index, first_best_end_index)
            return (first_best_score_tuple, first_best_score_tuple)

        second_best_score = fs_sorted[i]
        second_best_start_index = i

        while i < size and fs_sorted[i] == second_best_score:
            i += 1

        second_best_end_index = i - 1

        first_best_score_tuple = (first_best_score, first_best_start_index, first_best_end_index)
        second_best_score_tuple = (second_best_score, second_best_start_index, second_best_end_index)

        return (first_best_score_tuple, second_best_score_tuple)
    #so it will randomly select an index from either first_best score tuple, or the second best tuple
    #it return a tuple of the parent, and the index, 
    #we do this to keep variation in our pool
    def choose_from_group(self, pop_sorted, fs_tuples, group):
        i = group % 2
        selected_group = fs_tuples[i]

        start_index = selected_group[1]
        end_index = selected_group[2] + 1

        selected_index = random.randrange(start_index, end_index)
        return (pop_sorted[selected_index], selected_index)
    #returns a x,y parents
    def random_parents(self, pop):
        pop = np.array(pop)
        fitness_scores = np.array([fitness(gen) for gen in pop])

        order = np.argsort(fitness_scores)[::-1]
        pop_sorted = pop[order]
        fs_sorted = fitness_scores[order]

        fs_tuples = self.find_best_scores(fs_sorted)

        x_info = self.choose_from_group(pop_sorted, fs_tuples, 0)
        y_info = self.choose_from_group(pop_sorted, fs_tuples, 1)

        if fs_tuples[0][0] == fs_tuples[1][0]:
            while x_info[1] == y_info[1]:
                y_info = self.choose_from_group(pop_sorted, fs_tuples, 1)

        return (x_info, y_info)

 
    

#choice a parent, we want to find a parent that is near the top 
#however if we keep choice the top choise we get stuck at the local max 
#so we pick a random parent from a group of the top choice



    
    
    

    

'''
b c g 
a x f 
s d e 
Find path that does s->g, we can usase dfs, bfs, SABC, we want to run a robot agent; acctions is 
up up right right, after preform seequence, hopeful they can reach g 
s -> up -> a; we didn't think about this

envirmant is , probabilitic
one of the nodes/locationb could be lost, p(s->up->a) = n%

p(s'|s,a)
s is the current state, 
a is action
s' next start
state transition model
need a strategy/st. if the agent step into undesired state to correct itself by stepping out of it and eventually find the path
p(a|s,up) = 80%
p(s|s,up) = 10%
p(d|s,up) = 10%
idea is to know what action to take under a state under each state

solution is our policy

proabiliic policy, pi(a|s) = n%

determinitic policy
a=pi(s)
this is a python dict, give it 

propabilitics, if action what I might due 
deterministic poliy what action what I will do

to get policty

how the good an action should be quantifited

reward a numeric signal recieved by aggent, signal is negative number; 

1. we want a policy, st it, leads the agent to tthje goal if it folds
2. needs to evalue actions under all states
3. use reward, negative number; keep the path short
returns 
'''





    

