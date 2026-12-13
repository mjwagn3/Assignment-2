# Eight Queens Genetic Algorithm

## Overview

This project implements a Genetic Algorithm in Python to solve the classic Eight Queens Problem. The objective is to place eight queens on a chessboard so that no two queens can attack each other.

The algorithm evolves a population of candidate solutions through parent selection, crossover, mutation, and fitness evaluation until a valid solution is found or a generation limit is reached.

## Features

- Genetic Algorithm implementation
- Fitness-based parent selection
- Crossover and mutation operations
- Population evolution across generations
- Fitness tracking and analysis
- Generation ancestry tracing
- Performance visualization with Matplotlib
- Experiments using multiple population sizes

## Files

### Assignment2.py
Main driver program that:

- Creates initial populations
- Runs the genetic algorithm
- Collects fitness statistics
- Generates fitness graphs

### Genetic.py
Contains the `Genetic_Algorthim` class which implements:

- Parent selection
- Reproduction (crossover)
- Mutation
- Population evolution
- Fitness tracking
- Solution path reconstruction

### eight_queen_fitness.py
Contains the fitness function used to evaluate board configurations.

Fitness is calculated as:

```
Fitness = 28 - Attacking Queen Pairs
```

A fitness score of **28** represents a valid solution where no queens attack each other.

## Requirements

Install the required libraries:

```bash
pip install numpy matplotlib
```

## Running the Project

Run the main program:

```bash
python Assignment2.py
```

The program will:

1. Generate random populations.
2. Run the genetic algorithm.
3. Search for a valid Eight Queens solution.
4. Display fitness statistics and graphs.

## Population Sizes Tested

The algorithm was tested with the following population sizes:

- 50
- 100
- 200
- 500

For each population size, the program records:

- Maximum Fitness
- Average Fitness
- Minimum Fitness

These values are plotted to visualize convergence across generations.

## Concepts Demonstrated

This project demonstrates the following Artificial Intelligence concepts:

- Genetic Algorithms
- Evolutionary Computation
- Search and Optimization
- Fitness Evaluation Functions
- Parent Selection Strategies
- Mutation and Crossover
- Data Visualization
- Performance Analysis

## Acknowledgements

The fitness evaluation function contained in `eight_queen_fitness.py` was provided as part of the assignment by Professor Xing Fang for IT 340 at Illinois State University.

The genetic algorithm implementation, including parent selection, crossover, mutation, population evolution, fitness tracking, solution tracing, and visualization, was developed by Michael Wagner.
## Author

Michael Wagner
Computer Science Graduate  
Illinois State University
