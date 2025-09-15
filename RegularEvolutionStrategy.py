from audioop import ratecv
from random import uniform, gauss


class RegularEvolutionStrategy:
    def __init__(self, mu, lmbd, sigma):
        self._mu = mu
        self._lmbd = lmbd
        self._sigma = sigma
        self._arg_area = None
        self._solutions = []
        self._offsprings = []
        self._func = None

    def _prepare(self):
        for i in range(self._mu):
            temp_item = uniform(self._arg_area[0], self._arg_area[1]), uniform(self._arg_area[0], self._arg_area[1])
            self._solutions.append(temp_item)

    def _get_best(self):
        rate = {}
        for i in range(len(self._offsprings)):
            rate[self._offsprings[i]] = self._func(self._offsprings[i][0], self._offsprings[i][1])
        sorted_items = sorted(rate.items(), key=lambda item: item[1])
        rate = dict(sorted_items)
        k = list(rate.keys())
        return k[:self._mu]

    def _get_offsprings_for_parent(self, parent_ind):
        for i in range(self._lmbd):
            new_el_1 = self._solutions[parent_ind][0] + gauss(0, self._sigma)
            new_el_2 = self._solutions[parent_ind][1] + gauss(0, self._sigma)
            while ((new_el_1 in self._arg_area) and (new_el_2 in self._arg_area)):
                new_el_1 = self._solutions[parent_ind][0] + gauss(0, self._sigma)
                new_el_2 = self._solutions[parent_ind][1] + gauss(0, self._sigma)
            self._offsprings.append((new_el_1, new_el_2))

    def _distance(self, x, y):

        return (((x[0] - y[0]) ** 2) + ((x[1] - y[1]) ** 2)) ** 0.5

    def _find_max_distance(self):
        rate = {}
        t_i = 0
        for i in range(len(self._solutions)):
            for j in range(len(self._solutions)):
                rate[t_i] = self._distance(self._solutions[i], self._solutions[j])
                t_i += 1
        return max(rate.values())

    def run(self, func, arg_area, stop_eps):
        self._func = func
        self._arg_area = arg_area
        self._prepare()
        iteration_values = []

        while True:
            for parent_ind in range(len(self._solutions)):
                self._get_offsprings_for_parent(parent_ind)
            self._solutions = self._get_best()
            self._offsprings.clear()
            iteration_values.append(self._solutions[0])
            if self._find_max_distance() <= stop_eps:
                break

        return self._solutions[0], iteration_values
