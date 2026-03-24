import random

class KnapsackChrom:
    _capacity = 0
    _values = []
    _weights = []
    
    def __init__(self, chrom):
        self.chrom = tuple(chrom)
        self.fitness = self.get_fitness_score()

    def get_fitness_score(self):
        fit_score, weight = 0, 0
        for i, val in enumerate(self._values):
            if self.chrom[i] == 1:
                fit_score += val
                weight += self._weights[i]
        if weight > self._capacity:
            return 0
        return fit_score

def gen_init_population(capacity, values, weights):
    KnapsackChrom._capacity = capacity
    KnapsackChrom._values = values
    KnapsackChrom._weights = weights
    population = set()
    chroms_list = []
    items_num = len(values)
    count = 2 ** (items_num-1)
    # count = 2 ** items_num
    while len(population) != count:
        bits = [random.choice([0, 1]) for _ in range(items_num)]
        population.add(tuple(bits))
    for chrom in population:
        chroms_list.append(KnapsackChrom(chrom))
    return chroms_list

def crossover(parent1, parent2):
    bits_no = len(parent1.chrom)
    child1 = KnapsackChrom(tuple(parent1.chrom[0:bits_no // 2] + parent2.chrom[bits_no // 2:]))
    child2 = KnapsackChrom(tuple(parent2.chrom[0:bits_no // 2] + parent1.chrom[bits_no // 2:]))
    return [child1, child2]

def mutation(child):
    gene = random.randint(0, len(child.chrom) - 1)
    mutate = list(child.chrom)
    if mutate[gene] == 1:
        mutate[gene] = 0
    else:
        mutate[gene] = 1
    child.chrom = tuple(mutate)
    child.fitness = child.get_fitness_score()
    return child

def selection(population):
    population.sort(key=lambda chrom: chrom.fitness, reverse=True)
    parents = population[0:2]
    return parents

def next_gen(population):
    reproduction_rate = 0.5
    crossover_rate = 0.7
    mutate_rate = 0.08
    next_gen = []
    parents = selection(population)
    while len(next_gen) <= len(population):
        children = []
        if random.random() <= reproduction_rate:
            children = parents
        else:
            if random.random() <= crossover_rate:
                children = crossover(parents[0], parents[1])
            if len(children) != 0:
                # mutation(children[random.randint(0, len(children)-1)])
                for child in children:
                    if random.random() <= mutate_rate:
                        mutation(child)
        next_gen.extend(children)
    return next_gen[:len(population)]

def knapsack(max_weight, values, weights, gen_no):
    population = gen_init_population(max_weight, values, weights)
    for _ in range(gen_no):
        population = next_gen(population)
    population = sorted(population, key=lambda chrom: chrom.fitness, reverse=True)
    return population[0]

def main():
    weights = [12, 7, 11, 8, 9, 6, 4, 5, 3, 2]
    values = [24, 13, 23, 15, 16, 10, 8, 9, 6, 4]
    max_weight = 30
    gen_no = 500
    optimal_chrom = knapsack(max_weight, values, weights, gen_no)
    print(f"Optimal Chromosome:\n{optimal_chrom.chrom}")
    print(f"Score: {optimal_chrom.fitness}")

if __name__ == '__main__':
    main()

# population = gen_init_population(max_weight, values, weights)
# selection(population)
# print(population)

# weights = [7, 2, 1, 9]
# values = [5, 4, 7, 2]
# max_weight  = 15

# def selection(population):
#     samples_num = 4
#     parents = []
#     big_tour_idx = random.sample(range(0, len(population)), samples_num)
#     mini_tour_1, mini_tour_2 = big_tour_idx[:samples_num // 2], big_tour_idx[samples_num // 2:]
#     if population[mini_tour_1[0]].fitness >= population[mini_tour_1[1]].fitness:
#         parents.append(population[mini_tour_1[0]])
#     else:
#         parents.append(population[mini_tour_1[1]])
#     if population[mini_tour_2[0]].fitness >= population[mini_tour_2[1]].fitness:
#         parents.append(population[mini_tour_2[0]])
#     else:
#         parents.append(population[mini_tour_2[1]])
#     return parents

# def create_init_population(capacity, values, weights):
#     KnapsackChrom._capacity = capacity
#     KnapsackChrom._values = values
#     KnapsackChrom._weights = weights
#     bits_no = len(values)
#     min, max = [0] * bits_no, [1] * bits_no
#     random1, random2 = min.copy(), max.copy()
#     random1[0], random1[-1] = 1, 1
#     random2[0], random2[-1] = 0, 0
#     return [KnapsackChrom(min), KnapsackChrom(max), KnapsackChrom(random1), KnapsackChrom(random2)]

# def create_init_population(cap):
#     w = cap
#     bits_no = int(math.log(cap, 2)) + 1
#     min, max = [0] * bits_no, [0] * bits_no
#     n = len(max) - 1
#     while w != 0:
#         if w % 2 == 1:
#             max[n] = 1
#         n = n - 1
#         w = w // 2
#     return [tuple(min), tuple(max)]

# def get_fitness_score(capacity, values, weights, chrom):
#     fit_score, weight = 0, 0
#     for i, val in enumerate(values):
#         if chrom[i] == 1:
#             fit_score += val
#             weight += weights[i]
#     if fit_score > capacity:
#         return 0
#     return fit_score